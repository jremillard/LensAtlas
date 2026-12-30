# Inspection zoom system, first example, 16 to 1

- lens: US9151936B2/table-1
- source: US9151936B2
- example: Table 1, first example, in text.md
- type: inspection lens
- elements: 16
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

| position | d5 | d6 | d11 | d17 | d20 |
|---|---|---|---|---|---|
| 1 | 7.17 | 0 | 57 | 3 | 64 |
| 2 | 7.17 | 55.2 | 1.8 | 61.73 | 5.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.576 | 2 | 1.7254 / 34.47 |  |
| 2 | 37.013 | 7 | 1.5302 / 76.58 |  |
| 3 | 2214.3 | 0.1 | air |  |
| 4 | 74.931 | 6.5 | 1.7545 / 35.1 |  |
| 5 | 76.45 | d5 | air |  |
| 6 | infinity | d6 | air |  |
| 7 | -193.73 | 2.2 | 1.4879 / 76.58 |  |
| 8 | 24.019 | 5.23 | air |  |
| 9 | -77.997 | 1.8 | 1.6203 / 63.10 |  |
| 10 | 17.841 | 4.5 | 1.7254 / 34.47 |  |
| 11 | 65.137 | d11 | air |  |
| 12 | 39.228 | 1.8 | 1.8063 / 29.6 |  |
| 13 | 25.976 | 7 | 1.4398 / 94.6 |  |
| 14 | -58.156 | 0.1 | air |  |
| 15 | 64.554 | 3 | 1.4398 / 94.6 |  |
| 16 | -172.37 | 0.3 | air |  |
| 17 | infinity | d17 | air | diaphragm |
| 18 | -33.59 | 3.2 | 1.7254 / 34.47 |  |
| 19 | -14.935 | 1.5 | 1.6203 / 63.10 |  |
| 20 | 74.944 | d20 | air |  |
| 21 | 555.55 | 3 | 1.4398 / 94.6 |  |
| 22 | -32.737 | 2 | 1.7584 / 34.47 |  |
| 23 | -53.246 | 71.5 | air |  |
| 24 | 35.563 | 10.28 | 1.6229 / 60.08 |  |
| 25 | -131.46 | 7.26 | 1.8083 / 46.25 |  |
| 26 | 34.476 | 9.2 | air |  |
| 27 | 88.532 | 8.15 | 1.6229 / 60.08 |  |
| 28 | -199.53 | 150 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | lateral magnification | position 1, object 5 m in front | -0.010417 |  | 1e-05 | printed | text |
| magnification_2 | lateral magnification | position 2, object 5 m in front | -0.166667 |  | 0.0003 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed are the ranges of the moving groups, not a table of settings. Position 1 takes the lower
  ends of all ranges, position 2 the upper ends of groups 2 and 4; the focusing distance is 7.17 in
  both, the end that belongs to an object at 5 m.
- The printed reciprocal magnifications are -96 to -6; calculated are -95.92 and -6.01.
- The paraxial image lies 149.4 behind the last surface at position 1 and 174.0 at position 2,
  printed is 150. At the high magnification a small turn of the focusing group makes up for it.
- The object can stand 1 to 5 m in front of surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
