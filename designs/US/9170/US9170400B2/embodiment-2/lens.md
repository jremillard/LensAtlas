# Miniature camera lens, 6 elements, 4.82 mm, f/2.2

- lens: US9170400B2/embodiment-2
- source: US9170400B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.82
- f_number: 2.2
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.82 mm at f/2.2, with a half field of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.615 | 0.57 | 1.544 / 55.9 | element 1, asphere |
| 2 | 6.603 | 0.11 | air | asphere |
| 3 | infinity | 0.463 | air | stop |
| 4 | 4.523 | 0.364 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.142 | 0.441 | air | asphere |
| 6 | 4.377 | 0.404 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.001 | 0.207 | air | asphere |
| 8 | 169.595 | 0.788 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.607 | 0.288 | air | asphere |
| 10 | -1.52 | 0.728 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.272 | 0.279 | air | asphere |
| 12 | 12.601 | 0.45 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.247 | 0.7 | air | asphere |
| 14 | infinity | 0.37 | 1.517 / 64.2 |  |
| 15 | infinity | 0.549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.0744 | -7.8194E-03 | 7.669E-04 | -2.0448E-03 | -2.6932E-04 | 7.9096E-04 | -4.6084E-04 |
| 2 | -1 | -1.174E-02 | -4.2235E-04 | 8.7266E-04 | -1.494E-03 | -2.9129E-04 | 4.3524E-05 |
| 4 | -15.187 | -4.9118E-02 | -6.9412E-03 | -4.1732E-03 | 1.9325E-03 | 2.9683E-04 | -3.8695E-04 |
| 5 | -6.9369 | -3E-02 | -5.5635E-03 | 1.4667E-03 | -9.1372E-05 | 6.1184E-05 | -8.5484E-06 |
| 6 | -20 | 1.5168E-03 | 4.2342E-04 | 8.9049E-04 | -3.9118E-04 | 4.5066E-05 | -1.952E-06 |
| 7 | -17.338 | -3.0542E-03 | -1.8491E-03 | 3.3753E-04 | -5.3834E-05 | 4.9765E-06 | 0 |
| 8 | -1095.3 | -2.2986E-03 | 5.2941E-04 | -8.2626E-04 | 5.0398E-04 | -5.8274E-05 | -3.3573E-07 |
| 9 | -3.4591 | 1.0686E-02 | 2.4739E-03 | 2.1023E-04 | -1.0201E-05 | -6.265E-06 | 0 |
| 10 | -4.6565 | 2.6607E-02 | -4.5253E-04 | -1.0396E-03 | 7.4467E-05 | 1.5477E-05 | -4.3424E-06 |
| 11 | -4.5963 | -1.7951E-02 | 4.6034E-03 | -8.1033E-04 | 1.6355E-04 | -4.0912E-06 | -1.5539E-06 |
| 12 | -1 | -5.6727E-02 | 1.8753E-03 | 9.0096E-04 | -4.0936E-05 | -5.4388E-06 | 2.2647E-07 |
| 13 | -5.2235 | -2.6766E-02 | 3.729E-03 | -3.7094E-04 | 1.6742E-05 | -8.2782E-08 | -1.3166E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.58 | mm | 0.0606 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.67 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -137.56 | mm | 1.1 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.04 | mm | 0.0563 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
