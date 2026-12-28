# Wide-angle lens, 5 elements, 2.83 mm, f/2.05

- lens: US11668898B2/embodiment-6
- source: US11668898B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.05
- half_field_deg: 45.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.83 mm at f/2.05, with a half field of 45.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.161 | air | stop |
| 2 | 1.488 | 0.475 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.329 | 0.26 | air | asphere |
| 4 | -166.518 | 0.398 | 1.544 / 56 | element 2, asphere |
| 5 | -3.771 | -0.255 | air | asphere |
| 6 | infinity | 0.366 | air |  |
| 7 | -1.991 | 0.348 | 1.66 / 20.4 | element 3, asphere |
| 8 | 13.612 | 0.118 | air | asphere |
| 9 | 3.761 | 0.748 | 1.529 / 45.4 | element 4, asphere |
| 10 | -0.68 | 0.079 | air | asphere |
| 11 | -17.847 | 0.446 | 1.534 / 55.9 | element 5, asphere |
| 12 | 0.69 | 0.7 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.9118 | 1.0928E-01 | 1.8549E-02 | -3.8067E-01 | 9.7302E-01 | -1.0799E+00 | 0 | 0 |
| 3 | -90 | 1.0503E-01 | -6.2183E-01 | 1.3672E+00 | -2.9434E+00 | 1.7153E+00 | 0 | 0 |
| 4 | -1 | -2.3299E-01 | 9.6441E-01 | -9.6691E+00 | 3.5419E+01 | -6.7825E+01 | 4.7599E+01 | 0 |
| 5 | -2.6567 | -1.7275E-01 | -8.1675E-01 | 1.434E+00 | -3.7219E+00 | 5.0161E+00 | -2.2217E+00 | 0 |
| 7 | 3.6561 | -2.2891E-01 | -8.6549E-01 | 3.1409E+00 | -7.3572E+00 | 1.1121E+01 | -6.2525E+00 | 0 |
| 8 | -1 | -4.0484E-01 | 2.4461E-01 | -3.2914E-01 | 6.558E-01 | -5.924E-01 | 1.9922E-01 | 0 |
| 9 | -89.899 | -5.6954E-02 | 7.728E-02 | -4.6708E-01 | 8.2301E-01 | -7.1452E-01 | 3.0629E-01 | -5.0807E-02 |
| 10 | -4.1676 | -2.2956E-01 | 5.7144E-01 | -8.314E-01 | 7.2145E-01 | -3.4152E-01 | 8.2151E-02 | -7.9174E-03 |
| 11 | -88.463 | -9.3445E-02 | -1.3534E-01 | 1.6591E-01 | -6.709E-02 | 1.226E-02 | -8.6561E-04 | 0 |
| 12 | -5.2906 | -1.2448E-01 | 6.4389E-02 | -2.5148E-02 | 6.7609E-03 | -1.1843E-03 | 1.1989E-04 | -5.3021E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.93 | mm | 0.0314 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.09 | mm | 0.0567 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.23 | mm | 0.00984 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
