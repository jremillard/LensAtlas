# Zoom lens, 10 elements, 36.77 to 184.996 mm, f/3.2 to 11.16

- lens: US6094313A/example-3
- source: US6094313A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 36.77 to 184.996
- f_number: 3.2 to 11.16
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 10 elements and
6 aspheric surfaces. The focal length is 36.77 to 184.996 mm at f/3.2 to 11.16. The table gives 5
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 36.7699 | 3.2 | not given | 0.52205 | 3.3554 | 19.6442 | 9.284882 |
| 2 | 38.8997 | 3.3 | not given | 1.60767 | 3.3554 | 18.67493 | 10.891131 |
| 3 | 86.4994 | 5.77 | not given | 17.66806 | 2.5876 | 7.79543 | 40.934407 |
| 4 | 166.4784 | 10.13 | not given | 21.94833 | 2.2 | 2.10922 | 95.905079 |
| 5 | 184.9965 | 11.16 | not given | 22.37488 | 2.1701 | 1.45 | 108.702289 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.67659 | 4 | 1.48749 / 70.2 | element 1 |
| 2 | -218.83084 | 0.77 | air | asphere |
| 3 | -85.57688 | 1.7 | 1.84666 / 23.8 | element 2 |
| 4 | -194.50118 | d4 | air | asphere |
| 5 | -41.82721 | 1.2 | 1.788 / 47.4 | element 3 |
| 6 | 15.33153 | 1.05 | air |  |
| 7 | 21.04459 | 2.65 | 1.84666 / 23.8 | element 4 |
| 8 | -40.71156 | d8 | air | asphere |
| 9 | infinity | 0.75 | air | stop |
| 10 | -123.87517 | 3.45 | 1.497 / 81.6 | element 5 |
| 11 | -11.00113 | 0.1 | air | asphere |
| 12 | -12.93161 | 1.2 | 1.80349 / 30.4 | element 6 |
| 13 | 11.98236 | 7.5 | 1.6968 / 55.5 | element 7 |
| 14 | 1560.56224 | 1.534 | air | asphere |
| 15 | 104.00739 | 3.5 | 1.7 / 48.1 | element 8 |
| 16 | -15.47475 | d16 | air |  |
| 17 | -59.10758 | 3.6 | 1.80518 / 25.4 | element 9 |
| 18 | -20.28826 | 1.128 | air |  |
| 19 | -15.54446 | 1.6 | 1.7725 / 49.6 | element 10, asphere |
| 20 | 55.52074 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -9.7995E-07 | 4.94472E-09 | 1.29021E-11 | -2.69215E-13 |
| 4 | 0 | -8.59031E-07 | -6.01175E-09 | 1.45525E-11 | 1.44589E-13 |
| 8 | 0 | 4.88254E-07 | 2.44934E-07 | -7.39528E-09 | 8.92442E-11 |
| 11 | 0 | 5.3089E-05 | 5.1436E-07 | 1.58959E-09 | 4.06351E-11 |
| 14 | 0 | 2.5336E-05 | 8.46022E-08 | -3.12384E-09 | 2.32086E-11 |
| 19 | 0 | 2.5779E-05 | 7.8006E-08 | -1.5033E-10 | 1.7915E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.7699 | mm | 0.147 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 38.8997 | mm | 0.156 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 86.4994 | mm | 0.346 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 166.4784 | mm | 0.666 | printed | lens table of Example 3 in text.md |
| f_5 | focal length | position 5 | 184.9965 | mm | 0.74 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 4, 8, 16 of the patent change from position to position. The zoom range
  is 38.9 to 166.48 mm, positions 2 to 4. Positions 1 and 5 are the extended ends that the patent
  adds.
