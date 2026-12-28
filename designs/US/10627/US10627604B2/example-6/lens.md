# Wide-angle lens, 5 elements, 2.64 mm, f/2.2

- lens: US10627604B2/example-6
- source: US10627604B2
- example: Example 6, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.64
- f_number: 2.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 2.64 mm at f/2.2, with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.251 | 0.4 | 1.5348 / 55.7 | element 1, conic |
| 2 | 3.136 | 1.167 | air | conic |
| 3 | 7.34 | 0.4 | 1.5348 / 55.7 | element 2, conic |
| 4 | 4.395 | 3.585 | air | conic |
| 5 | 8.097 | 4.02 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -2.174 | -0.386 | air | asphere |
| 7 | infinity | 0.854 | air | stop |
| 8 | -134.118 | 1.083 | 1.5348 / 55.7 | element 4, asphere |
| 9 | -2.633 | 0.098 | air | asphere |
| 10 | -3.823 | 0.299 | 1.6503 / 21.5 | element 5, asphere |
| 11 | 6.239 | 0.577 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 3.615 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -397.8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.1951 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1.896 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0.7103 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | -4.33E-03 | -9.398E-04 | 1.451E-04 | -1.803E-05 | 0 | 0 | 0 |
| 6 | -3.609 | 1.739E-02 | -1.08E-02 | 2.558E-03 | -2.113E-04 | 0 | 0 | 0 |
| 8 | 0 | 6.921E-02 | -2.678E-02 | 1.385E-03 | 3.062E-03 | -7.957E-04 | -2.427E-04 | 7.871E-05 |
| 9 | -14.6 | -6.612E-02 | 4.812E-02 | -2.804E-02 | 8.764E-03 | -9.62E-04 | -2.261E-04 | 5.85E-05 |
| 10 | 0 | -8.44E-03 | 2.211E-02 | -1.035E-02 | -6.132E-04 | 1.625E-03 | -3.237E-04 | 1.332E-05 |
| 11 | 0 | -6.72E-03 | 2.356E-02 | -1.278E-02 | 2.215E-03 | 3.796E-04 | -1.03E-04 | -6.187E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.64 | mm | 0.0106 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
