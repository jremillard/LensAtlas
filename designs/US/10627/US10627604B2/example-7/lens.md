# Wide-angle lens, 5 elements, 2.73 mm, f/2.4

- lens: US10627604B2/example-7
- source: US10627604B2
- example: Example 7, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 2.4
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 6
aspheric surfaces. The focal length is 2.73 mm at f/2.4, with a half field of 70 degrees.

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
| 1 | -266.505 | 0.4 | 1.5348 / 55.7 | element 1 |
| 2 | 3.656 | 1.228 | air | conic |
| 3 | 7.667 | 0.4 | 1.5348 / 55.7 | element 2, conic |
| 4 | 5.11 | 6.2 | air | conic |
| 5 | 5.321 | 1.1 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -1.95 | -0.355 | air | asphere |
| 7 | infinity | 0.587 | air | stop |
| 8 | -4.695 | 1.725 | 1.5348 / 55.7 | element 4, asphere |
| 9 | -2.162 | 0.1 | air | asphere |
| 10 | -2.161 | 0.297 | 1.6503 / 21.5 | element 5, asphere |
| 11 | 76.027 | 0.577 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 3.448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1518 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -2.665 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 1.165 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | -1.396E-02 | 1.021E-03 | -6.709E-04 | -1.225E-04 | 0 | 0 | 0 |
| 6 | -6.171 | 2.032E-02 | -1.235E-02 | 1.809E-03 | -1.639E-04 | 0 | 0 | 0 |
| 8 | 0 | 1.449E-01 | -7.772E-02 | 3.051E-02 | -6.145E-03 | -6.294E-04 | 5.731E-04 | -8.187E-05 |
| 9 | -9.359 | -2.249E-02 | -1.723E-02 | 8.103E-03 | 4.484E-03 | -4.543E-03 | 1.317E-03 | -1.345E-04 |
| 10 | 0 | 8.884E-02 | -7.456E-02 | 3.918E-02 | -3.89E-03 | -3.951E-03 | 1.404E-03 | -1.348E-04 |
| 11 | 0 | 2.771E-02 | 9.635E-03 | -1.942E-02 | 1.547E-02 | -5.114E-03 | 4.335E-04 | 5.474E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
