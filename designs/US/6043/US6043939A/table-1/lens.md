# Zoom lens, 9 elements, 23.83 to 87.3 mm, f/5.7 to 9.6

- lens: US6043939A/table-1
- source: US6043939A
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.83 to 87.3
- f_number: 5.7 to 9.6
- half_field_deg: 1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 9
elements and 4 aspheric surfaces. The focal length is 23.83 to 87.3 mm at f/5.7 to 9.6, with a half
field of 1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 23.83 | 5.7 | 1 | 3.49 | 8.94 | 3.274907 |
| 2 | 87.3 | 9.6 | not given | 12.4 | 1.68 | 38.954354 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.366 | 4.55 | 1.57698 / 40.6 | element 1 |
| 2 | -48.979 | 0.35 | air |  |
| 3 | -31.251 | 1.03 | 1.834 / 29.9 | element 2 |
| 4 | 109.027 | 0.1 | air |  |
| 5 | 9.89 | 1.06 | 1.49 / 62.3 | element 3 |
| 6 | 18.073 | d6 | air |  |
| 7 | infinity | 1.45 | air | stop |
| 8 | -7.569 | 1 | 1.58583 / 61.7 | element 4 |
| 9 | -10.746 | 0.1 | air |  |
| 10 | 15.551 | 1.99 | 1.48749 / 70.4 | element 5 |
| 11 | -16.559 | 0.72 | air |  |
| 12 | -318.548 | 1 | 1.834 / 28 | element 6 |
| 13 | 24.285 | 0.4 | air |  |
| 14 | 83.925 | 1.66 | 1.78351 / 25.8 | element 7, asphere |
| 15 | -21.065 | d15 | air | asphere |
| 16 | -8.448 | 1.01 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -15.226 | 0.14 | air | asphere |
| 18 | -12.291 | 1 | 1.68813 / 57.1 | element 9 |
| 19 | -350.071 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0052914 | -8.13299E-05 | -2.019424E-07 | -4.03458E-09 | -2.6135E-11 |
| 15 | -0.2862547 | 5.392107E-05 | 3.418549E-07 | 7.225541E-09 | 5.483224E-11 |
| 16 | -1.565352 | 3.673472E-05 | 1.46835E-07 | -4.638741E-09 | -9.780608E-11 |
| 17 | 0.3636807 | -3.604812E-05 | -3.494592E-07 | -2.384278E-09 | -6.824539E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.83 | mm | 0.0953 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the index of surface 10 is printed as 1.43749 and taken as 1.48749. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
