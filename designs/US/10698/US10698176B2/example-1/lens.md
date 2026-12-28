# Wide-angle lens, 4 elements, 3.43 mm, f/2.4

- lens: US10698176B2/example-1
- source: US10698176B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.4
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 3.43 mm at f/2.4, with a half field of 65 degrees.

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
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30 | 0.5 | 1.5346 / 56.1 | element 1 |
| 2 | 2.008 | 1.154 | air |  |
| 3 | -19.627 | 1.816 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -4.459 | -0.132 | air | asphere |
| 5 | infinity | 1.552 | air | stop |
| 6 | 2.968 | 1.859 | 1.5346 / 56.1 | element 3, asphere |
| 7 | -2.081 | 0.081 | air | asphere |
| 8 | -3.11 | 0.397 | 1.6503 / 21.5 | element 4, asphere |
| 9 | 65.466 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 3.915 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.603E-02 | -8.159E-03 | 1.557E-03 | -4.678E-04 |
| 4 | -4.387 | -3.696E-02 | 4.489E-03 | -9.314E-04 | 1.125E-04 |
| 6 | 0 | -1.596E-02 | 2.626E-03 | -2.849E-04 | 4.258E-05 |
| 7 | -0.1568 | 6.939E-03 | 1.374E-02 | -3.804E-03 | 4.79E-04 |
| 8 | 0 | -3.116E-02 | 2.349E-02 | -6.777E-03 | 6.236E-04 |
| 9 | 0 | -1.861E-02 | 8.021E-03 | -2.004E-03 | 1.796E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.051 | mm | 0.0324 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.361 | mm | 0.0829 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.625 | mm | 0.021 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.555 | mm | 0.0364 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
