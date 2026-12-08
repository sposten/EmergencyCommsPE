# EmergencyCommsPE — The "Pro Enough" Guide to Ham Radio & Emergency Communications

A friendly, practical, zero-gatekeeping guide to staying in touch when the phones go quiet: family plans and alerts, FRS and GMRS, satellite texting, how radio works, getting your Technician license, and serving on a local emergency net.

## Files in This Repository

- **[`pro-enough-ham-radio-emergency-comms-guide.md`](pro-enough-ham-radio-emergency-comms-guide.md)** — Full Markdown source (with SVG figures, Mermaid diagrams, tables, and exercises).
- **[`pro-enough-ham-radio-emergency-comms-guide.html`](pro-enough-ham-radio-emergency-comms-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-ham-radio-emergency-comms-guide.pdf`](pro-enough-ham-radio-emergency-comms-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and [`figures/make_figures.py`](figures/make_figures.py), the script that regenerates them.

## What's Inside

1. **Part 1: When the Phones Go Quiet** — Why communications fail in disasters (power, congestion, damage), the communications ladder, WEA/EAS/NOAA Weather Radio, a family communications plan, license-free FRS, MURS and CB, GMRS (and the cheap-handheld certification problem), and satellite messaging on phones, messengers and PLBs.
2. **Part 2: How Radio Actually Works** — Frequency, wavelength and bands; modulation; propagation (line of sight, repeaters, HF skip, NVIS); antennas over watts; coax, SWR, decibels and a little Ohm's law; RF safety and interference.
3. **Part 3: Getting Your Ham License** — What Part 97 allows and forbids (and the emergency exception, accurately), Technician/General/Extra privileges, studying the 2026–2030 Technician pool, exam day, fees, and call signs.
4. **Part 4: On the Air** — Choosing a first radio, repeaters/offsets/tones, keypad and CHIRP programming, phonetics and procedure words, nets and check-ins, ICS-213 and radiogram message handling, ARES/RACES/SKYWARN/CERT, APRS/Winlink/FT8, and batteries and solar.
5. **Part 5: Running Scenario — Jordan's First Storm** — From zero to licensed Technician, a handheld and a simple home station, joining the net, and serving through a storm that takes cell service down for a day, with four realistic messages for the neighborhood.
6. **Part 6: Mesh, Neighborhoods and When It Doesn't Work** — Meshtastic and LoRa mesh, a neighborhood comms plan, and a "Nobody can hear me" troubleshooting playbook.
7. **Appendix A:** The "Pro Enough" Emergency Comms Cheat Sheet (frequencies, services, repeater math, formulas, net habits, go-kit).
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (rules, organizations, courses, books, software, channels).
10. **Appendix D:** Answers to the Try It Yourself problems.

## Build

To regenerate the SVG figures and rebuild the standalone HTML and PDF locally:

```bash
uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-ham-radio-emergency-comms-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-ham-radio-emergency-comms-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
