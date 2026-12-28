# Wide-angle lens, 4 elements, 2.17 mm, f/3

- lens: US10698176B2/example-7
- source: US10698176B2
- example: Example 7, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.17
- f_number: 3
- half_field_deg: 60.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 2.17 mm at f/3, with a half field of 60.6 degrees.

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
- Half field: 60.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.088 | 0.4 | 1.5348 / 55.7 | element 1 |
| 2 | 1.381 | 0.827 | air |  |
| 3 | -7.284 | 2.172 | 1.5348 / 55.7 | element 2, asphere |
| 4 | -4.814 | 0.088 | air | asphere |
| 5 | infinity | 0.981 | air | stop |
| 6 | 1.775 | 1.181 | 1.5348 / 55.7 | element 3, asphere |
| 7 | -2.781 | 0.05 | air | asphere |
| 8 | -5.925 | 0.4 | 1.6503 / 21.5 | element 4, asphere |
| 9 | 22.508 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 1.895 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.25E-02 | -8.56E-03 | 1.764E-03 | -1.525E-03 |
| 4 | 5.674 | -3.88E-02 | 1.345E-02 | 1.631E-02 | -6.53E-02 |
| 6 | 0 | -4.063E-02 | -2.792E-03 | -1.631E-03 | 1.357E-04 |
| 7 | 1.369 | -6.472E-02 | 1.315E-02 | 3.065E-03 | 6.413E-04 |
| 8 | 0 | -1.063E-01 | 2.527E-02 | -6.042E-03 | 3.765E-03 |
| 9 | 0 | -5.4E-03 | 3.82E-03 | -1.237E-03 | 4.962E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.17 | mm | 0.00868 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.086 | mm | 0.0407 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.317 | mm | 0.163 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.227 | mm | 0.0178 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.173 | mm | 0.0574 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
