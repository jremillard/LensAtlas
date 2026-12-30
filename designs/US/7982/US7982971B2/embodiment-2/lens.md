# Zoom lens, 17 elements, 4.2 mm

- lens: US7982971B2/embodiment-2
- source: US7982971B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: not given
- half_field_deg: 35.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 17 elements with spherical surfaces only. The focal length is 4.2 mm,
with a half field of 35.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 35.54 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -661.56817 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 93.63791 | 6.25604 | air |  |
| 3 | 131.92925 | 11.98501 | 1.43387 / 95.1 | element 2 |
| 4 | -131.92925 | 6.4637 | air |  |
| 5 | 137.77074 | 7.17227 | 1.5924 / 68.3 | element 3 |
| 6 | -443.82912 | 0.2 | air |  |
| 7 | 60.64315 | 7.76509 | 1.816 / 46.62 | element 4 |
| 8 | 241.42781 | 1.07 | air |  |
| 9 | 163.80936 | 0.8 | 1.882997 / 40.76 | element 5 |
| 10 | 12.12689 | 5.63939 | air |  |
| 11 | -47.68675 | 0.7 | 1.882997 / 40.76 | element 6 |
| 12 | 56.34539 | 1.58223 | air |  |
| 13 | 27.31755 | 4.57329 | 1.84666 / 23.78 | element 7 |
| 14 | -35.82783 | 0.19979 | air |  |
| 15 | -79.93199 | 0.7 | 1.834 / 37.16 | element 8 |
| 16 | 52.89552 | 52.48 | air |  |
| 17 | -24.65293 | 0.6 | 1.834 / 37.16 | element 9 |
| 18 | 44.61161 | 1.68242 | 1.92286 / 18.9 | element 10 |
| 19 | -292.1937 | 1.7 | air |  |
| 20 | infinity | 3.09507 | air | stop |
| 21 | 6256.61087 | 3.59432 | 1.698947 / 30.13 | element 11 |
| 22 | -21.88155 | 1.50922 | air |  |
| 23 | -155.27028 | 5.1784 | 1.548141 / 45.79 | element 12 |
| 24 | -12.86446 | 0.75 | 1.882997 / 40.76 | element 13 |
| 25 | -780.13607 | 3.50009 | air |  |
| 26 | 26.08531 | 5.34296 | 1.518229 / 58.9 | element 14 |
| 27 | -64.05592 | 18.36906 | air |  |
| 28 | 113.65935 | 0.525 | 1.84666 / 23.78 | element 15 |
| 29 | 18.19822 | 1.37301 | air |  |
| 30 | 23.06662 | 4.709 | 1.518229 / 58.9 | element 16 |
| 31 | -34.35748 | 0.19995 | air |  |
| 32 | 18.89124 | 5.27642 | 1.48749 / 70.23 | element 17 |
| 33 | -141.08187 | 4.725 | air |  |
| 34 | infinity | 21 | 1.701536 / 41.24 |  |
| 35 | infinity | 6.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 5.247635 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 5.24 | mm | 0.021 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 16, 19 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
