# Zoom lens, 16 elements, 7.435 to 34.93 mm, f/2.81 to 4.03

- lens: US6718132B2/example-8
- source: US6718132B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.435 to 34.93
- f_number: 2.81 to 4.03
- half_field_deg: 32.02 to 7.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus and portable
information terminal apparatus". It has 16 elements and 6 aspheric surfaces. The focal length is
7.435 to 34.93 mm at f/2.81 to 4.03, with a half field of 32.02 to 7.58 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.435 | 2.806 | 32.023 | 1 | 11.605 | 6.554 | 3.705 | 2.129 |
| 2 | 15.965 | not given | not given | 6.285 | 6.32 | 2.573 | 7.148 | 2.667 |
| 3 | 34.93 | 4.025 | 7.583 | 11.615 | 0.99 | 1.01 | 9.646 | 1.732 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.039 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 19.608 | 2.186 | 1.62041 / 60.3 | element 2 |
| 3 | 38.055 | 0.1 | air |  |
| 4 | 19.092 | 0.04 | 1.5194 / 52.1 | element 3, asphere |
| 5 | 19.621 | 2.992 | 1.72916 / 54.7 | element 4 |
| 6 | -139.892 | d6 | air |  |
| 7 | -59.538 | 0.04 | 1.5194 / 52.1 | element 5, asphere |
| 8 | -90.088 | 0.8 | 1.834 / 37.3 | element 6 |
| 9 | 7.288 | 2.427 | air |  |
| 10 | -14.597 | 0.835 | 1.48749 / 70.4 | element 7 |
| 11 | 9.669 | 1.897 | 1.80518 / 25.5 | element 8 |
| 12 | -30287.998 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 13.442 | 0.04 | 1.5194 / 52.1 | element 9, asphere |
| 15 | 13.284 | 1.154 | 1.48749 / 70.4 | element 10 |
| 16 | 24.525 | d16 | air |  |
| 17 | 8.75 | 2.923 | 1.48749 / 70.4 | element 11, asphere |
| 18 | -29.084 | 0.1 | air |  |
| 19 | 15.202 | 2.49 | 1.58913 / 61.3 | element 12 |
| 20 | -14.402 | 0.1 | air | asphere |
| 21 | -66.558 | 2.049 | 1.7725 / 49.6 | element 13 |
| 22 | -8.35 | 1.542 | 1.8061 / 33.3 | element 14 |
| 23 | 5.887 | d23 | air |  |
| 24 | 11.59 | 0.08 | 1.5194 / 52.1 | element 15, asphere |
| 25 | 10.967 | 3.295 | 1.48749 / 70.4 | element 16 |
| 26 | -41.067 | d26 | air |  |
| 27 | infinity | 0.927 | 1.54892 / 69.3 |  |
| 28 | infinity | 0.8 | air |  |
| 29 | infinity | 0.5 | 1.5 / 64 |  |
| 30 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.3384 | -8.16702E-06 | -6.83542E-08 | 5.0119E-10 | -2.99601E-12 |
| 7 | 0 | 1.35267E-04 | -2.9502E-06 | 6.64739E-08 | -7.9286E-10 |
| 14 | -3.13741 | 1.03101E-04 | -1.7393E-06 | -6.7796E-08 | 6.72154E-09 |
| 17 | -1.23838 | -2.90971E-05 | 1.99782E-06 | -7.63156E-08 | 8.21115E-10 |
| 20 | -7.69343 | 1.34716E-04 | -1.1139E-06 | -4.77502E-08 | 7.36021E-10 |
| 24 | -0.1219 | 9.1256E-05 | 2.41138E-06 | -1.3977E-07 | 2.43613E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.435 | mm | 0.0297 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 15.965 | mm | 0.0639 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 34.93 | mm | 0.14 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
