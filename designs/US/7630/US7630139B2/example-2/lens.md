# Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.5

- lens: US7630139B2/example-2
- source: US7630139B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.743 to 32.255
- f_number: 3.5 to 5.5
- half_field_deg: 38.62 to 6.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 13 elements and 3 aspheric surfaces. The focal length is 4.743 to 32.255
mm at f/3.5 to 5.5, with a half field of 38.62 to 6.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.743 | 3.5 | 38.625 | 13.2561 | 0.6168 | 9.137 | 0.7312 | 9.331 | 0.499172 |
| 2 | 13.414 | 3.805 | 14.54 | 4.471 | 12.7093 | 5.8296 | 2.7585 | 7.3037 | 0.499043 |
| 3 | 32.255 | 5.5 | 6.38 | 0.9229 | 21.087 | 1 | 7.8003 | 2.2619 | 0.49773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.546 | 0.7 | 1.82114 / 24.1 | element 1 |
| 2 | 11.047 | 3 | air | asphere |
| 3 | infinity | 13.85 | 1.90366 / 31.3 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 25.715 | 2 | 1.92286 / 20.9 | element 2 |
| 6 | -52.076 | 0.6 | 1.8061 / 33.3 | element 3 |
| 7 | 19.218 | d7 | air |  |
| 8 | 39.746 | 0.6 | 1.84666 / 23.8 | element 4 |
| 9 | 13.291 | 2.46 | 1.72916 / 54.7 | element 5 |
| 10 | -65.314 | 0.1 | air |  |
| 11 | 16.957 | 1.95 | 1.72916 / 54.7 | element 6 |
| 12 | -181.542 | d12 | air |  |
| 13 | -14.476 | 0.908 | 1.92286 / 20.9 | element 7 |
| 14 | -6.657 | 0.6 | 1.8042 / 46.5 | element 8 |
| 15 | 13.066 | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 6.933 | 1.82 | 1.58144 / 40.9 | element 9 |
| 18 | -94.51 | 2.86 | air |  |
| 19 | 8.175 | 2.8 | 1.497 / 81.6 | element 10 |
| 20 | -4.927 | 0.6 | 1.80518 / 25.5 | element 11 |
| 21 | 58.521 | 1.03 | air |  |
| 22 | -7.794 | 0.7 | 1.607 / 27.1 | element 12 |
| 23 | -118.211 | d23 | air | asphere |
| 24 | 75.574 | 2.25 | 1.53048 / 55.7 | element 13, asphere |
| 25 | -8.393 | d25 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.0262E-04 | -1.0226E-06 | 1.0248E-08 | -9.6537E-11 |
| 23 | 0 | 9.2146E-04 | 1.1444E-05 | -2.1929E-06 | 5.1818E-08 |
| 24 | 0 | -1.2146E-04 | 2.954E-06 | -4.2768E-07 | 1.0786E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.743 | mm | 0.019 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.414 | mm | 0.0537 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 32.255 | mm | 0.129 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
