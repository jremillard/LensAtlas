# Zoom lens, 16 elements, 15.451 to 29.1 mm, f/2.91 to 2.99

- lens: US12276778B2/example-2
- source: US12276778B2
- example: Numerical Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.451 to 29.1
- f_number: 2.91 to 2.99
- half_field_deg: 55.84 to 35.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging device". It has 16 elements
and 6 aspheric surfaces. The focal length is 15.451 to 29.1 mm at f/2.91 to 2.99, with a half field
of 55.84 to 35.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d23 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.451 | 2.91 | 55.841 | 24.106 | 1 | 4.362 | 1.999 | 2.907 | 13.768 |
| 2 | 21.205 | 2.91 | 45.071 | 11.497 | 2.845 | 2.517 | 2.447 | 3.442 | 18.493 |
| 3 | 29.1 | 2.991 | 35.258 | 1 | 4.362 | 1 | 3.578 | 3.445 | 24.224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.684 | 1.5 | 1.8707 / 40.73 | element 1 |
| 2 | 19.242 | 4.391 | air |  |
| 3 | 28.804 | 1.2 | 1.6935 / 53.2 | element 2, asphere |
| 4 | 16.289 | 10.83 | air | asphere |
| 5 | -41.646 | 0.8 | 1.59282 / 68.62 | element 3 |
| 6 | 62.86 | 0.2 | air |  |
| 7 | 48.315 | 6.598 | 1.73037 / 32.23 | element 4 |
| 8 | -54.14 | d8 | air |  |
| 9 | 30.419 | 3.943 | 1.7552 / 27.53 | element 5 |
| 10 | -114.973 | 3.588 | air |  |
| 11 | 609.554 | 2.672 | 1.437 / 95.1 | element 6 |
| 12 | -43.004 | 0.8 | 2.00069 / 25.46 | element 7 |
| 13 | 81.183 | 0.2 | air |  |
| 14 | 44.977 | 2.524 | 1.61997 / 63.88 | element 8 |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 3.189 | air | stop |
| 17 | -35.568 | 0.8 | 1.95375 / 32.32 | element 9 |
| 18 | -140.627 | d18 | air |  |
| 19 | 17.431 | 1 | 2.00069 / 25.46 | element 10 |
| 20 | 12.938 | 6.897 | 1.497 / 81.61 | element 11 |
| 21 | -55.17 | 0.2 | air |  |
| 22 | 26.343 | 3.671 | 1.61881 / 63.85 | element 12, asphere |
| 23 | -70.075 | d23 | air | asphere |
| 24 | -144.89 | 0.8 | 1.91082 / 35.25 | element 13 |
| 25 | 25.92 | d25 | air |  |
| 26 | 37.682 | 5.228 | 1.92286 / 20.88 | element 14 |
| 27 | -27.286 | 0.2 | air |  |
| 28 | -52.223 | 0.8 | 2.00069 / 25.46 | element 15 |
| 29 | 45.679 | 4.006 | air |  |
| 30 | -71.422 | 1.344 | 1.85135 / 40.1 | element 16, asphere |
| 31 | 1030.011 | d31 | air | asphere |
| 32 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.43315 | 2.68966E-05 | -7.00337E-08 | 1.88812E-10 | -1.21497E-13 | -3.56905E-16 |
| 4 | -0.264495 | 5.5514E-07 | -1.00886E-07 | -8.13545E-11 | 1.00415E-12 | -4.08886E-15 |
| 22 | 0 | -1.40215E-05 | -6.45599E-09 | -5.24081E-10 | 3.26115E-12 | -3.12121E-14 |
| 23 | 0 | 2.33066E-05 | -1.95881E-08 | -7.31914E-10 | 4.91914E-12 | -4.24454E-14 |
| 30 | 0 | -2.3563E-04 | 1.08544E-06 | -6.29397E-09 | 3.34135E-11 | -1.2087E-13 |
| 31 | 0 | -1.88067E-04 | 1.23142E-06 | -4.86586E-09 | 1.72347E-11 | -3.3519E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.451 | mm | 0.0618 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.205 | mm | 0.0848 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
