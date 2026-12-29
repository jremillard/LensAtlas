# Zoom lens, 18 elements, 29.3 to 131.221 mm, f/4.65 to 5.8

- lens: US5442485A/embodiment-1
- source: US5442485A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.3 to 131.221
- f_number: 4.65 to 5.8
- half_field_deg: 36.44 to 9.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 18 elements and
2 aspheric surfaces. The focal length is 29.3 to 131.221 mm at f/4.65 to 5.8, with a half field of
36.44 to 9.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d23 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.3 | 4.65 | 36.44 | 0.904 | 17.636 | 12.958 | 4.254 | 0.85 | 38.573428 |
| 2 | 60.494 | 5.1 | 19.67 | 9.993 | 8.859 | 6.709 | 2.808 | 23.058 | 38.567637 |
| 3 | 131.221 | 5.8 | 9.36 | 25.421 | 3.62 | 1 | 1 | 40.881 | 38.551383 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.0915 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 46.7016 | 0.48 | air |  |
| 3 | 49.2022 | 6.77 | 1.6968 / 55.52 | element 2 |
| 4 | 332.6239 | 0.12 | air |  |
| 5 | 67.1941 | 5.03 | 1.497 / 81.61 | element 3 |
| 6 | -11556.9695 | d6 | air |  |
| 7 | -3114.5609 | 1.1 | 1.834 / 37.16 | element 4 |
| 8 | 23.9087 | 3.2614 | air |  |
| 9 | 140.0742 | 1.1 | 1.83481 / 42.72 | element 5 |
| 10 | 34.4378 | 0.15 | air |  |
| 11 | 32.7345 | 3.85 | 1.84666 / 23.78 | element 6 |
| 12 | -417.8987 | 1.1 | 1.713 / 53.84 | element 7 |
| 13 | 46.3873 | d13 | air |  |
| 14 | -26.3954 | 1.1 | 1.58267 / 46.33 | element 8 |
| 15 | 28.6409 | 2.8978 | 1.80518 / 25.43 | element 9 |
| 16 | -94.801 | 1.65 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 40.7038 | 3.09 | 1.6516 / 58.52 | element 10 |
| 19 | 1497.2437 | 0.12 | air |  |
| 20 | 30.3708 | 5.25 | 1.497 / 81.61 | element 11 |
| 21 | -53.5304 | 0.6841 | air |  |
| 22 | -32.6418 | 1.85 | 1.84666 / 23.88 | element 12, asphere |
| 23 | 155.6688 | d23 | air |  |
| 24 | 25.7399 | 6 | 1.54041 / 51 | element 13 |
| 25 | -48.8721 | 0.15 | air |  |
| 26 | 29.259 | 1.1 | 1.834 / 37.16 | element 14 |
| 27 | 16.1128 | 0.3545 | air |  |
| 28 | 17.2694 | 2.7546 | 1.48749 / 70.2 | element 15 |
| 29 | 28.052 | 2.3593 | 1.7552 / 27.51 | element 16 |
| 30 | 66.2395 | 1.6735 | air |  |
| 31 | -172.2618 | 1.1 | 1.7725 / 49.66 | element 17, asphere |
| 32 | 44.3423 | d32 | air |  |
| 33 | 35.8619 | 2.65 | 1.56138 / 45.18 | element 18 |
| 34 | 41.7893 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 1.7917E-06 | 5.5485E-09 | -1.3869E-11 | 4.3644E-14 |
| 31 | 0 | -3.432E-05 | -8.0261E-08 | 3.2524E-10 | -2.8653E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.3 | mm | 0.117 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60.494 | mm | 0.242 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 131.221 | mm | 0.525 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
