# Miniature camera lens, 5 elements, 4.3 mm, f/2.6

- lens: US8743478B2/table-1
- source: US8743478B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.6
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.3 mm at f/2.6, with a half field of
32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.54334 | 0.565 | 1.544 / 55.9 | element 1, asphere |
| 2 | -50.0205 | -0.006 | air | asphere |
| 3 | infinity | 0.149 | air | stop |
| 4 | -28.9687 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.6968 | 0.526 | air | asphere |
| 6 | -1.99721 | 0.374 | 1.634 / 23.8 | element 3, asphere |
| 7 | -2.61127 | 0.144 | air | asphere |
| 8 | 7.0822 | 0.433 | 1.544 / 55.9 | element 4, asphere |
| 9 | -28.9855 | 0.659 | air | asphere |
| 10 | 1.31851 | 0.406 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.05266 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.306355 | 2.50446E-03 | -1.55993E-02 | 1.52702E-02 | -4.34215E-02 | 0 | 0 |
| 2 | -30 | -4.942E-02 | 2.4778E-02 | -2.25423E-02 | -2.73589E-02 | 2.53422E-02 | 0 |
| 4 | -20 | -6.1449E-03 | 9.23046E-02 | -1.89711E-02 | -6.14602E-03 | 3.76475E-02 | 0 |
| 5 | 2.88304 | 4.9973E-02 | 4.34781E-02 | 9.45095E-02 | -1.6287E-01 | 1.56936E-01 | 0 |
| 6 | 0.0427633 | -7.6747E-02 | 2.50419E-02 | -3.96334E-02 | 3.46322E-02 | -2.39569E-02 | 0 |
| 7 | 2.87761 | -8.66151E-02 | 6.7296E-02 | -1.73962E-02 | 1.33287E-02 | 1.68817E-03 | 0 |
| 8 | -20 | -5.089E-02 | 8.88439E-03 | -4.10142E-04 | -6.15772E-04 | 2.04068E-04 | 0 |
| 9 | -20 | -1.28834E-02 | -3.94794E-03 | 8.50755E-04 | 8.77634E-05 | -6.24845E-05 | 0 |
| 10 | -6.29779 | -7.52268E-02 | 8.16349E-03 | 3.31543E-04 | -6.50499E-05 | 0 | 0 |
| 11 | -4.56785 | -5.78631E-02 | 1.00587E-02 | -1.68186E-03 | 3.97827E-05 | 2.08062E-05 | -1.24326E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.16 | mm | 0.0413 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.54 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.5 | mm | 0.084 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.77 | mm | 0.166 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
