(function () {
  var root = document.getElementById("main");
  if (!root || !window.Katsuji) return;

  var writingMode;
  var frame;
  var resizeTimer;

  function typeset() {
    var mode = getComputedStyle(root).writingMode;
    // 转屏后按新的书写方向配置标点。
    if (mode !== writingMode) {
      Katsuji.setPunctConfig({
        rotateColon: mode === "vertical-rl" || mode === "vertical-lr",
        punctAlign: "center",
      });
      writingMode = mode;
    }

    // 先排视口内的段落。同一容器再次排版会取消上一次任务。
    Katsuji.typeset(root, {
      hanFallback: false,
      hangingPunctuation: {
        hangLeftIndent: true,
        hangLeft: false,
        hangRight: "stops",
      },
    }).catch(function (error) {
      console.error("Katsuji 排版失败", error);
    });
  }

  function schedule() {
    clearTimeout(resizeTimer);
    resizeTimer = undefined;
    cancelAnimationFrame(frame);
    frame = requestAnimationFrame(typeset);
  }

  // 先解除旧行宽和断点，让缩放中的文字自然换行。停止缩放后再精排。
  window.addEventListener("resize", function () {
    cancelAnimationFrame(frame);
    if (writingMode && resizeTimer === undefined) {
      Katsuji.resetHangAdjustments(root);
    }
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(schedule, 100);
  });
  if (document.fonts) {
    document.fonts.addEventListener("loadingdone", schedule);
    document.fonts.ready.then(schedule, schedule);
  } else {
    schedule();
  }
})();
