# Viewfinder with relay lens for a reflex camera, magnification 0.76

- lens: US6430375B2/embodiment-3
- source: US6430375B2
- example: Embodiment 3 (Table 3) in text.md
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
| 5 | 13.168 | 3.476 | 1.72916 / 54.7 | element 2 |
| 6 | -37.368 | 2.548 | air |  |
| 7 | -10.778 | 1.3 | 1.80518 / 25.4 | element 3 |
| 8 | 31.257 | 1.983 | air |  |
| 9 | -13.701 | 3.414 | 1.804 / 46.6 | element 4 |
| 10 | -11.458 | 0.2 | air |  |
| 11 | -84.987 | 2.186 | 1.7725 / 49.6 | element 5 |
| 12 | -35.771 | 0.2 | air |  |
| 13 | 25.288 | 5.761 | 1.7725 / 49.6 | element 6 |
| 14 | -25.288 | 5.95 | air |  |
| 15 | -10.089 | 1.5 | 1.7859 / 44.2 | element 7 |
| 16 | -73.98 | 1.958 | air |  |
| 17 | -28.963 | 6.415 | 1.7725 / 49.6 | element 8 |
| 18 | -13.489 | 11 | air |  |
| 19 | 51.915 | 4.31 | 1.834 / 37.2 | element 9 |
| 20 | -51.915 | 5.747 | air |  |
| 21 | 25.159 | 1 | 1.84666 / 23.8 | element 10 |
| 22 | 11.444 | 2.933 | air |  |
| 23 | 34.9 | 3.461 | 1.72916 / 54.7 | element 11 |
| 24 | -65.507 | 6.936 | air |  |
| 25 | -26.968 | 6.221 | 1.7725 / 49.6 | element 12 |
| 26 | -10.4 | 1 | 1.62004 / 36.3 | element 13 |
| 27 | -19.332 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_relay | focal length of the relay lens, surfaces 5 to 18 |  | 23.513 | mm | 0.03 | printed | Table 3 in text.md |
| f_magnifier | focal length of the magnifier, surfaces 19 to 27 |  | 30.115 | mm | 0.03 | printed | Table 3 in text.md |
| f_relay_negative | focal length of the lens at surfaces 15 and 16 |  | -15.021 | mm | 0.01 | printed | Table 3 in text.md |
| f_magnifier_negative | focal length of the lens at surfaces 21 and 22 |  | -25.653 | mm | 0.01 | printed | Table 3 in text.md |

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
