  @override
  Widget build(BuildContext context) {
    // Pird design: brand header, calm body text, clear primary/secondary buttons.
    final isButtonLocked = _countdown > 0;
    const pirdBlue = Color(0xff1450E0);
    const pirdTeal = Color(0xff05B4C8);
    final bodyColor = Theme.of(context).textTheme.bodyMedium?.color;

    return AlertDialog(
      contentPadding: EdgeInsets.zero,
      clipBehavior: Clip.antiAlias,
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20.0)),
      content: SingleChildScrollView(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Container(
              padding: EdgeInsets.fromLTRB(24, 28, 24, 22),
              decoration: BoxDecoration(
                gradient: LinearGradient(
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                  colors: [pirdBlue, pirdTeal],
                ),
              ),
              child: Column(
                children: [
                  Container(
                    width: 64,
                    height: 64,
                    decoration: BoxDecoration(
                      color: Colors.white.withOpacity(0.18),
                      shape: BoxShape.circle,
                    ),
                    child: Icon(Icons.gpp_maybe_outlined,
                        color: Colors.white, size: 36),
                  ),
                  SizedBox(height: 14),
                  Text(
                    translate("scam_title"),
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      color: Colors.white,
                      fontWeight: FontWeight.bold,
                      fontSize: 20.0,
                    ),
                  ),
                ],
              ),
            ),
            Padding(
              padding: EdgeInsets.fromLTRB(24, 20, 24, 4),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    translate("scam_text1"),
                    style: TextStyle(
                        fontSize: 15.0, height: 1.5, color: bodyColor),
                  ),
                  SizedBox(height: 14),
                  Container(
                    padding: EdgeInsets.all(12),
                    decoration: BoxDecoration(
                      color: Colors.orange.withOpacity(0.12),
                      borderRadius: BorderRadius.circular(12),
                      border:
                          Border.all(color: Colors.orange.withOpacity(0.5)),
                    ),
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Icon(Icons.warning_amber_rounded,
                            color: Colors.orange, size: 22),
                        SizedBox(width: 10),
                        Expanded(
                          child: Text(
                            translate("scam_text2"),
                            style: TextStyle(
                                fontSize: 14.0, height: 1.5, color: bodyColor),
                          ),
                        ),
                      ],
                    ),
                  ),
                  SizedBox(height: 6),
                  InkWell(
                    borderRadius: BorderRadius.circular(8),
                    onTap: () {
                      setState(() {
                        show_warning = !show_warning;
                      });
                    },
                    child: Row(
                      children: [
                        Checkbox(
                          value: show_warning,
                          activeColor: pirdBlue,
                          onChanged: (value) {
                            setState(() {
                              show_warning = value ?? false;
                            });
                          },
                        ),
                        Expanded(
                          child: Text(
                            translate("Don't show again"),
                            style: TextStyle(fontSize: 14.0, color: bodyColor),
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            Padding(
              padding: EdgeInsets.fromLTRB(24, 4, 24, 20),
              child: Row(
                children: [
                  Expanded(
                    child: OutlinedButton(
                      onPressed: () {
                        Navigator.of(context).pop();
                      },
                      style: OutlinedButton.styleFrom(
                        padding: EdgeInsets.symmetric(vertical: 14),
                        shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(12)),
                      ),
                      child: Text(
                        translate("Decline"),
                        style: TextStyle(fontWeight: FontWeight.bold),
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                      ),
                    ),
                  ),
                  SizedBox(width: 12),
                  Expanded(
                    child: ElevatedButton(
                      onPressed: isButtonLocked
                          ? null
                          : () {
                              Navigator.of(context).pop();
                              _serverModel.toggleService();
                              if (show_warning) {
                                bind.mainSetLocalOption(
                                    key: "show-scam-warning", value: "N");
                              }
                            },
                      style: ElevatedButton.styleFrom(
                        backgroundColor: pirdBlue,
                        foregroundColor: Colors.white,
                        padding: EdgeInsets.symmetric(vertical: 14),
                        shape: RoundedRectangleBorder(
                            borderRadius: BorderRadius.circular(12)),
                      ),
                      child: Text(
                        isButtonLocked
                            ? "${translate("I Agree")} (${_countdown}s)"
                            : translate("I Agree"),
                        style: TextStyle(fontWeight: FontWeight.bold),
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
