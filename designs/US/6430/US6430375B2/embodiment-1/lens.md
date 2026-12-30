# Viewfinder with relay lens for a reflex camera, magnification 0.76

- lens: US6430375B2/embodiment-1
- source: US6430375B2
- example: Embodiment 1 (Table 1) in text.md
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
| 1 | 95 | 7.4 | 1.56883 / 56.3 | element 1 |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 115.862 | 1.56883 / 56.3 | prism |
| 4 | infinity | 1.5 | air |  |
| 5 | 13.727 | 2.737 | 1.72916 / 54.7 | element 2 |
| 6 | -36.947 | 2.48 | air |  |
| 7 | -10.8 | 1.5 | 1.8 / 25.7 | element 3 |
| 8 | 24.042 | 2.362 | air |  |
| 9 | -12.075 | 3.664 | 1.72916 / 54.7 | element 4 |
| 10 | -11.438 | 0.2 | air |  |
| 11 | -499.826 | 2.988 | 1.7725 / 49.6 | element 5 |
| 12 | -22.994 | 0.2 | air |  |
| 13 | 30.525 | 4.525 | 1.7725 / 49.6 | element 6 |
| 14 | -25.971 | 5.141 | air |  |
| 15 | -12.499 | 2.74 | 1.69162 / 37 | element 7 |
| 16 | 40.483 | 4.526 | air |  |
| 17 | -71.739 | 5.403 | 1.7725 / 49.6 | element 8 |
| 18 | -15.088 | 11.705 | air |  |
| 19 | -108.597 | 3.193 | 1.8 / 50.1 | element 9 |
| 20 | -32.221 | 0.368 | air |  |
| 21 | 45.671 | 1 | 1.80518 / 25.4 | element 10 |
| 22 | 15.863 | 2.181 | air |  |
| 23 | 53.767 | 3.748 | 1.79999 / 50.9 | element 11 |
| 24 | -47.346 | 13.097 | air |  |
| 25 | -46.843 | 4.742 | 1.79999 / 49.4 | element 12 |
| 26 | -13.473 | 1 | 1.73435 / 28.6 | element 13 |
| 27 | -20.933 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_relay | focal length of the relay lens, surfaces 5 to 18 |  | 23.445 | mm | 0.03 | printed | Table 1 in text.md |
| f_magnifier | focal length of the magnifier, surfaces 19 to 27 |  | 28.489 | mm | 0.03 | printed | Table 1 in text.md |
| f_relay_negative | focal length of the lens at surfaces 15 and 16 |  | -13.523 | mm | 0.01 | printed | Table 1 in text.md |
| f_magnifier_negative | focal length of the lens at surfaces 21 and 22 |  | -30.644 | mm | 0.01 | printed | Table 1 in text.md |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
