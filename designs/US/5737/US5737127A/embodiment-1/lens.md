# Zoom lens, 22 elements, 8.29 to 414.27 mm

- lens: US5737127A/embodiment-1
- source: US5737127A
- example: Table 1, First Embodiment in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.29 to 414.27
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "System of focusing zoom lens". It has
22 elements with spherical surfaces only. The focal length is 8.29 to 414.27 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 25.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d15 | d24 | d43 |
|---|---|---|---|---|---|
| 1 | 8.29 | 5.19 | 271.41 | 4.88 | 21.62384 |
| 2 | 207.13 | 177.57 | 40.25 | 63.66 | 21.61802 |
| 3 | 414.27 | 187.93 | 4.68 | 88.87 | 21.61214 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 417.806 | 4.4 | 1.80517 / 25.4 | element 1 |
| 2 | 249.576 | 1.57 | air |  |
| 3 | 252.156 | 27 | 1.43387 / 95.1 | element 2 |
| 4 | -2755.44 | 0.25 | air |  |
| 5 | 289.201 | 20.5 | 1.497 / 81.6 | element 3 |
| 6 | 5362.652 | 0.25 | air |  |
| 7 | 228.488 | 16.5 | 1.5924 / 68.3 | element 4 |
| 8 | 556.837 | d8 | air |  |
| 9 | 462.765 | 2.1 | 1.88299 / 40.9 | element 5 |
| 10 | 53.344 | 10 | air |  |
| 11 | -119.742 | 2.05 | 1.83499 / 42.7 | element 6 |
| 12 | 152.374 | 7.7 | air |  |
| 13 | -63.629 | 2.1 | 1.80236 / 46.7 | element 7 |
| 14 | 69.269 | 13.51 | 1.84665 / 23.9 | element 8 |
| 15 | -103.884 | d15 | air |  |
| 16 | -5186.084 | 8.32 | 1.56907 / 71.3 | element 9 |
| 17 | -175.269 | 0.2 | air |  |
| 18 | 1144.3 | 2.3 | 1.84665 / 23.9 | element 10 |
| 19 | 117.761 | 14.67 | 1.497 / 81.6 | element 11 |
| 20 | -134.742 | 0.2 | air |  |
| 21 | 126.662 | 11.18 | 1.43426 / 94.8 | element 12 |
| 22 | -234.076 | 0.2 | air |  |
| 23 | 153.547 | 9.3 | 1.43426 / 94.8 | element 13 |
| 24 | -520.991 | d24 | air |  |
| 25 | infinity | 9.5 | air | stop |
| 26 | -64.259 | 1.7 | 1.72915 / 54.7 | element 14 |
| 27 | 30.471 | 9.8 | 1.84665 / 23.9 | element 15 |
| 28 | 194.374 | 22.08 | air |  |
| 29 | -51.46 | 6.12 | 1.51728 / 69.7 | element 16 |
| 30 | -69.343 | 12 | air |  |
| 31 | -154.655 | 2 | 1.88299 / 40.8 | element 17 |
| 32 | 48.043 | 2 | air |  |
| 33 | 51.949 | 10.6 | 1.51728 / 69.7 | element 18 |
| 34 | -69.186 | 0.2 | air |  |
| 35 | 303.779 | 2 | 1.80099 / 35 | element 19 |
| 36 | 51.526 | 12 | 1.51728 / 69.7 | element 20 |
| 37 | -44.187 | 0.2 | air |  |
| 38 | 50.045 | 2 | 1.80517 / 25.4 | element 21 |
| 39 | 43.054 | 9.4 | 1.51728 / 69.7 | element 22 |
| 40 | -154.266 | 0 | air |  |
| 41 | infinity | 33 | 1.58267 / 46.5 | plane plate |
| 42 | infinity | 13.2 | 1.51633 / 64 | plane plate |
| 43 | infinity | d43 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.29 | mm | 0.0332 | printed | Table 1, First Embodiment in text.md |
| f_2 | focal length | position 2 | 207.13 | mm | 0.829 | printed | Table 1, First Embodiment in text.md |
| f_3 | focal length | position 3 | 414.27 | mm | 1.66 | printed | Table 1, First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the third lens group and the rear focusing group. That is
  the plane surface 25.
- Radius 36 is printed 51.52G and taken as 51.526.
- The image stays 21.62 behind the last surface at all three positions within 0.006 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
