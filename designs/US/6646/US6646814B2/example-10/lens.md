# Zoom lens, 13 elements, 9.16 to 35.299 mm, f/2.05 to 2.65

- lens: US6646814B2/example-10
- source: US6646814B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.16 to 35.299
- f_number: 2.05 to 2.65
- half_field_deg: 33.7 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens, and image pickup device using
the same". It has 13 elements and 2 aspheric surfaces. The focal length is 9.16 to 35.299 mm at
f/2.05 to 2.65, with a half field of 33.7 to 9.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.16 | 2.05 | 33.7 | 1.1753 | 31.0299 | 12.7237 | 6.8068 | 4.4949 | 1.24 |
| 2 | 18.421 | 2.292 | 17.9 | 18.2721 | 13.933 | 7.4591 | 9.7056 | 6.8606 | 1.24 |
| 3 | 35.299 | 2.652 | 9.5 | 29.9465 | 2.2587 | 1.4564 | 11.9414 | 10.6275 | 1.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.0731 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 41.1526 | 8.3181 | 1.618 / 63.33 | element 2 |
| 3 | 143.3564 | 0.2 | air |  |
| 4 | 52.0209 | 5.0104 | 1.60311 / 60.64 | element 3 |
| 5 | 113.2265 | d5 | air |  |
| 6 | 54.2533 | 1.8721 | 1.72916 / 54.68 | element 4 |
| 7 | 12.7296 | 6.7529 | air |  |
| 8 | -95.8791 | 2.4875 | 1.84666 / 23.78 | element 5 |
| 9 | 57.86 | 3.0164 | air |  |
| 10 | -96.103 | 1.25 | 1.48749 / 70.21 | element 6 |
| 11 | 20.952 | 6 | 1.80518 / 25.42 | element 7 |
| 12 | -684.6836 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 25.1714 | 2.55 | 1.80518 / 25.42 | element 8 |
| 15 | 37.7119 | 2.6185 | air |  |
| 16 | 21.7475 | 3.6553 | 1.6935 / 53.2 | element 9, asphere |
| 17 | -46.9959 | 0.15 | air |  |
| 18 | 41.4814 | 0.8673 | 1.80518 / 25.42 | element 10 |
| 19 | 16.2748 | d19 | air |  |
| 20 | -11.3667 | 1.0361 | 1.80518 / 25.42 | element 11 |
| 21 | -22.5399 | 3.3249 | 1.618 / 63.33 | element 12 |
| 22 | -13.0258 | 0.15 | air |  |
| 23 | 35.7013 | 4.3145 | 1.497 / 81.54 | element 13, asphere |
| 24 | -24.9352 | d24 | air |  |
| 25 | infinity | 17 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air |  |
| 27 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 28 | infinity | 1 | air |  |
| 29 | infinity | 0.75 | 1.523 / 55 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -3.3474E-05 | 4.0384E-08 | -9.4709E-10 | 6.9086E-12 |
| 23 | 0 | -2.328E-05 | -1.4055E-08 | 2.9472E-10 | -1.4473E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.16 | mm | 0.0366 | printed | lens table of Example 10 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.24 | mm | 0.01 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 18.421 | mm | 0.0737 | printed | lens table of Example 10 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.24 | mm | 0.01 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 35.299 | mm | 0.141 | printed | lens table of Example 10 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.24 | mm | 0.01 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Even at the best focus the rays on the axis spread over about 9 micrometers, more than in the
  other examples. With A6 of surface 16 as -4.0e-9 the picture would be sharper, but this is not
  proven, so the numbers are kept as printed.
- The patent prints r15 = 37.7199 and the Abbe number 75.00 for the last plate. US6414799B1 prints
  the same lens with 37.7119 and 55.00; the focal lengths then agree to 0.001 mm.
