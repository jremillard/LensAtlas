# Viewfinder with relay lens for a reflex camera, magnification 0.76

- lens: US6430375B2/embodiment-2
- source: US6430375B2
- example: Embodiment 2 (Table 2) in text.md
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
| 5 | 14.971 | 3.207 | 1.72916 / 54.7 | element 2 |
| 6 | -36.905 | 2.294 | air |  |
| 7 | -10.478 | 1.5 | 1.80518 / 25.4 | element 3 |
| 8 | 33.118 | 2.412 | air |  |
| 9 | -11.639 | 1.615 | 1.7725 / 49.6 | element 4 |
| 10 | -10.768 | 0.2 | air |  |
| 11 | -35.956 | 3.041 | 1.7725 / 49.6 | element 5 |
| 12 | -15.493 | 0.2 | air |  |
| 13 | 25.845 | 5.562 | 1.7725 / 49.6 | element 6 |
| 14 | -25.845 | 6.347 | air |  |
| 15 | -11.365 | 1.5 | 1.79952 / 42.2 | element 7 |
| 16 | 131.954 | 3.426 | air |  |
| 17 | -27.97 | 5.772 | 1.7725 / 49.6 | element 8 |
| 18 | -13.576 | 9 | air |  |
| 19 | 48.202 | 4.369 | 1.834 / 37.2 | element 9 |
| 20 | -48.202 | 7.8 | air |  |
| 21 | 29.978 | 1 | 1.84666 / 23.8 | element 10 |
| 22 | 11.701 | 2.905 | air |  |
| 23 | 39.076 | 3.347 | 1.7725 / 49.6 | element 11 |
| 24 | -39.076 | 6.275 | air |  |
| 25 | -21.839 | 6.727 | 1.7725 / 49.6 | element 12 |
| 26 | -10.4 | 1 | 1.62004 / 36.3 | element 13 |
| 27 | -17.988 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_relay | focal length of the relay lens, surfaces 5 to 18 |  | 23.362 | mm | 0.03 | printed | Table 2 in text.md |
| f_magnifier | focal length of the magnifier, surfaces 19 to 27 |  | 30.381 | mm | 0.03 | printed | Table 2 in text.md |
| f_relay_negative | focal length of the lens at surfaces 15 and 16 |  | -13.027 | mm | 0.01 | printed | Table 2 in text.md |
| f_magnifier_negative | focal length of the lens at surfaces 21 and 22 |  | -23.25 | mm | 0.01 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Viewfinder of a medium-size single-lens reflex camera: condenser (surfaces 1, 2), prism (3, 4),
  relay lens (5 to 18), magnifier (19 to 27). The light comes from the focusing screen.
- The patent prints a magnification of 0.76 with a camera lens of 75 mm. The table gives 0.76 to
  0.77 for a screen that lies on surface 1 and an eye 20 mm behind the finder.
- The patent prints a diopter of -1.1 per meter. The table gives -1.5 for a screen on surface 1;
  about 4 mm in front of it would give the printed number. The patent does not print the distance of
  the screen.
- The table was read by an AI from the text of the patent and traced before it was taken.
