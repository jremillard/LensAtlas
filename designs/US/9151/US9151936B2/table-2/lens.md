# Inspection zoom system, second example, 16 to 1

- lens: US9151936B2/table-2
- source: US9151936B2
- example: Table 2, second example, in text.md
- type: inspection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom system by Carl Zeiss for looking at objects one to five meters away and enlarging them
sixteen times more or less, for a camera with a picture circle of 23 mm, from the patent "Optical
inspection system with a variation system consisting of five lens groups for imaging an object into
infinity".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), and the Abbe number is the one of the e line.

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 17.
- Aperture: not given in the text. The numerical aperture at the image is 0.05 at the lowest and
  0.025 at the highest magnification.
- Field: image heights up to 11.5.
- Image plane at the printed distance, the last thickness.

| position | d3 | d4 | d9 | d17 | d20 |
|---|---|---|---|---|---|
| 1 | 4.31 | 7.4 | 80.43 | 3.36 | 48.14 |
| 2 | 4.31 | 85.83 | 2 | 47.89 | 3.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.075 | 8.5 | 1.5302 / 76.58 |  |
| 2 | -67.802 | 3.5 | 1.6588 / 39.46 |  |
| 3 | -190.197 | d3 | air |  |
| 4 | infinity | d4 | air |  |
| 5 | 116.315 | 2.5 | 1.4398 / 94.6 |  |
| 6 | 27.98 | 3.32 | air |  |
| 7 | -35.992 | 2 | 1.6940 / 54.48 |  |
| 8 | 18.836 | 3.8 | 1.7254 / 34.47 |  |
| 9 | 273.846 | d9 | air |  |
| 10 | 29.853 | 4.9 | 1.4879 / 84.07 |  |
| 11 | -393.855 | 0.1 | air |  |
| 12 | 87.218 | 2.5 | 1.8881 / 40.52 |  |
| 13 | 20.982 | 4.8 | 1.4879 / 84.07 |  |
| 14 | -183.042 | 0.1 | air |  |
| 15 | 67.313 | 2.5 | 1.8881 / 40.52 |  |
| 16 | 1451.71 | 1 | air |  |
| 17 | infinity | d17 | air | diaphragm |
| 18 | -45.316 | 3.8 | 1.7254 / 34.47 |  |
| 19 | -13.143 | 2 | 1.6808 / 54.92 |  |
| 20 | 50.479 | d20 | air |  |
| 21 | 133.354 | 2.5 | 1.7434 / 32.0 |  |
| 22 | 79.34 | 3.2 | 1.4398 / 94.6 |  |
| 23 | -114.586 | 75 | air |  |
| 24 | 172.777 | 7.9 | 1.4879 / 84.07 |  |
| 25 | -43.089 | 3.5 | 1.5259 / 51.26 |  |
| 26 | -143.283 | 176.39 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | lateral magnification | position 1, object 5 m in front | -0.011236 |  | 4.6e-05 | printed | text |
| magnification_2 | lateral magnification | position 2, object 5 m in front | -0.179856 |  | 0.003023 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed are the ranges of the moving groups, not a table of settings. Position 1 takes the lower
  ends of all ranges, position 2 the upper ends of groups 2 and 4; the focusing distance is 4.31 in
  both, the end that belongs to an object at 5 m.
- The printed reciprocal magnifications are -89 to -5.56; calculated are -88.68 and -5.48.
- The paraxial image lies 175.6 behind the last surface at position 1 and 184.3 at position 2,
  printed is 176.39. At the high magnification a small turn of the focusing group makes up for it.
- The object can stand 1 to 5 m in front of surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
