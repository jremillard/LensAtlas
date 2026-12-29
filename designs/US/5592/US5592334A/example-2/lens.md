# Zoom lens, 6 elements, 36.2 to 67.5 mm, f/4.7 to 7.2

- lens: US5592334A/example-2
- source: US5592334A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 67.5
- f_number: 4.7 to 7.2
- half_field_deg: 30.8 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 36.2 to 67.5 mm at f/4.7 to 7.2, with a half field of 30.8 to
17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.7 | 30.8 | 3.474 | 13.426 | 9.868741 |
| 2 | 49.5 | 5.8 | 23.6 | 7.767 | 9.133 | 19.39677 |
| 3 | 67.5 | 7.2 | 17.7 | 11.33 | 5.57 | 32.01648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.438 | 1.2 | 1.80518 / 25.43 | element 1 |
| 2 | 10.789 | 0.5 | air |  |
| 3 | 10.817 | 3.62 | 1.48749 / 70.2 | element 2 |
| 4 | 29.751 | d4 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -8.381 | 1 | 1.834 / 37.16 | element 3 |
| 7 | -13.72 | 0.68 | air |  |
| 8 | -30.872 | 1.8 | 1.51118 / 51.02 | element 4 |
| 9 | -11.146 | 0.2 | air |  |
| 10 | -88.074 | 2.3 | 1.51823 / 58.96 | element 5 |
| 11 | -14.084 | d11 | air | asphere |
| 12 | -14.191 | 1.7 | 1.56873 / 63.16 | element 6, asphere |
| 13 | 209.277 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 8.5604E-05 | -4.0008E-07 | 1.2902E-08 |
| 12 | 0 | 8.4765E-05 | 2.058E-08 | 9.5184E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.869 | mm | 0.0395 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.5 | mm | 0.198 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.397 | mm | 0.0776 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.016 | mm | 0.128 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
