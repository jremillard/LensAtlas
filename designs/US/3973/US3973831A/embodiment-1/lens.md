# Symmetrical zoom lens for copying, 12 elements, magnification 0.264 to 3.79

- lens: US3973831A/embodiment-1
- source: US3973831A
- example: Text 1 in text.md
- type: copying zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 100.86 to 153.99
- wavelength_um: 0.5876
- reading: AI

## Description

A copying zoom lens by Canon Kabushiki Kaisha from the patent "Symmetrical lens system affording
variable magnification". It has 12 elements with spherical surfaces only. The focal length is 100.86
to 153.99 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | magnification | object distance | d6 | d19 | d25 |
|---|---|---|---|---|---|---|
| 1 | 100.86 | -0.264 | 453.0266 | 16.13 | 16.13 | 97.17095 |
| 2 | 119.31 | -0.359 | 425.1676 | 10.589 | 10.589 | 136.0886 |
| 3 | 153.99 | -1 | 288.0147 | 3.242 | 3.242 | 287.9514 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.18161 | 1.99514 | 1.6236 / 46.9 | element 1 |
| 2 | 70.30859 | 5.45201 | air |  |
| 3 | -55.64474 | 0.946 | 1.55957 / 61.2 | element 2 |
| 4 | 33.95923 | 1.23186 | air |  |
| 5 | 36.53544 | 3.45097 | 1.53269 / 45.9 | element 3 |
| 6 | 167.11292 | d6 | air |  |
| 7 | -538.71386 | 2.46077 | 1.69346 / 53.3 | element 4 |
| 8 | -46.78787 | 0.02358 | air |  |
| 9 | -895.93699 | 0.72497 | 1.66691 / 33 | element 5 |
| 10 | 52.6886 | 0.85464 | air |  |
| 11 | 60.71876 | 1.71222 | 1.66986 / 57.4 | element 6 |
| 12 | infinity | 1.89119 | air |  |
| 13 | infinity | 1.89119 | air | stop |
| 14 | infinity | 1.71222 | 1.66986 / 57.4 | element 7 |
| 15 | -60.71876 | 0.85464 | air |  |
| 16 | -52.6886 | 0.72497 | 1.66691 / 33 | element 8 |
| 17 | 895.93699 | 0.02358 | air |  |
| 18 | 46.78787 | 2.46077 | 1.69346 / 53.3 | element 9 |
| 19 | 538.71386 | d19 | air |  |
| 20 | -167.11292 | 3.45097 | 1.53269 / 45.9 | element 10 |
| 21 | -36.53544 | 1.23186 | air |  |
| 22 | -33.95923 | 0.946 | 1.55957 / 61.2 | element 11 |
| 23 | 55.64474 | 5.45201 | air |  |
| 24 | -70.30859 | 1.99514 | 1.6236 / 46.9 | element 12 |
| 25 | -43.18161 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.86 | mm | 0.403 | printed | Text 1 in text.md |
| f_2 | focal length | position 2 | 119.31 | mm | 0.477 | printed | Text 1 in text.md |
| f_3 | focal length | position 3 | 153.99 | mm | 0.616 | printed | Text 1 in text.md |
| magnification_1 | magnification | position 1 | -0.264 |  | 0.002 | printed | text.md, paragraph 19 |
| magnification_2 | magnification | position 2 | -0.359 |  | 0.002 | printed | text.md, paragraph 19 |
| magnification_3 | magnification | position 3 | -1 |  | 0.002 | printed | text.md, paragraph 19 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The description prints 1.6691 for the index of element 5 (and its mirror image 8), the claim
  prints 1.66691. The number of the claim is used: with it the three focal lengths, the
  magnifications and the constant distance of 623.94 mm between object and image follow; with 1.6691
  the focal length is 1.1 % too long.
- The lens is symmetrical about the stop. The magnifications 3.792 and 2.782, which the patent also
  prints, are positions 1 and 2 used backwards.
- The table was read by an AI from the text of the patent and traced before it was taken.
