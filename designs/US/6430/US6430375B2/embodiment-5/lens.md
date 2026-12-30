# Viewfinder with relay lens for a reflex camera, magnification 0.76

- lens: US6430375B2/embodiment-5
- source: US6430375B2
- example: Embodiment 5 (Table 5) in text.md
- type: viewfinder
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Finder optical system". It has
13 elements with spherical surfaces only. The magnification is 0.76 with a camera lens of 75 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object: the picture on the focusing screen, on surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 1 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105 | 7.4 | 1.56883 / 56.3 | element 1 |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 115.862 | 1.56883 / 56.3 | prism |
| 4 | infinity | 1.5 | air |  |
| 5 | 14.695 | 3.331 | 1.72916 / 54.7 | element 2 |
| 6 | -32.759 | 2.02 | air |  |
| 7 | -10.179 | 1.3 | 1.80518 / 25.4 | element 3 |
| 8 | 35.639 | 2.301 | air |  |
| 9 | -15.438 | 3.047 | 1.804 / 46.6 | element 4 |
| 10 | -10.931 | 0.2 | air |  |
| 11 | 132.147 | 2.656 | 1.7725 / 49.6 | element 5 |
| 12 | -36.027 | 0.2 | air |  |
| 13 | 35.926 | 5.459 | 1.7725 / 49.6 | element 6 |
| 14 | -21.292 | 3.962 | air |  |
| 15 | -11.231 | 1.5 | 1.7859 / 44.2 | element 7 |
| 16 | 51.84 | 4.549 | air |  |
| 17 | -28.584 | 7 | 1.7859 / 44.2 | element 8 |
| 18 | -13.909 | 10.914 | air |  |
| 19 | -51.359 | 3.377 | 1.85 / 48.5 | element 9 |
| 20 | -24.627 | 0.2 | air |  |
| 21 | 40.205 | 3.952 | 1.7 / 59.3 | element 10 |
| 22 | -161.366 | 0.15 | air |  |
| 23 | 17.323 | 1 | 1.84666 / 23.8 | element 11 |
| 24 | 10.581 | 16.578 | air |  |
| 25 | -64.954 | 4.804 | 1.7725 / 49.6 | element 12 |
| 26 | -11.45 | 1 | 1.6398 / 34.5 | element 13 |
| 27 | -22.086 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_relay | focal length of the relay lens, surfaces 5 to 18 |  | 23.7839 | mm | 0.7 | printed | Table 5 in text.md |
| f_magnifier | focal length of the magnifier, surfaces 19 to 27 |  | 30.278 | mm | 0.7 | printed | Table 5 in text.md |
| f_relay_negative | focal length of the lens at surfaces 15 and 16 |  | -11.625 | mm | 0.01 | printed | Table 5 in text.md |
| f_magnifier_negative | focal length of the lens at surfaces 23 and 24 |  | -34.451 | mm | 0.01 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Viewfinder of a medium-size single-lens reflex camera: condenser (surfaces 1, 2), prism (3, 4),
  relay lens (5 to 18), magnifier (19 to 27). The light comes from the focusing screen.
- The patent prints a magnification of 0.76 with a camera lens of 75 mm. The table gives 0.76 to
  0.77 for a screen that lies on surface 1 and an eye 20 mm behind the finder.
- The patent prints a diopter of -1.0 per meter. The table gives -1.4 for a screen on surface 1;
  about 4 mm in front of it would give the printed number. The patent does not print the distance of
  the screen.
- Here the focal lengths of the relay lens (24.11 mm) and the magnifier (30.79 mm) come out 1.5 %
  longer than printed. The magnification is the same as in the other embodiments, so the table is
  kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
