# Camera lens, 7 elements, 1 mm, f/2.86

- lens: US6999242B2/example-13
- source: US6999242B2
- example: Numerical Example 13, TABLE-US-00040 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.86
- half_field_deg: 29.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.86, with a half
field of 29.75 degrees.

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
- Half field: 29.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.686 | 0.21 | 1.80238 / 40.8 | element 1 |
| 2 | 0.838 | 0.31 | air | asphere |
| 3 | 1.532 | 0.29 | 1.84666 / 23.9 | element 2 |
| 4 | 4.456 | 2.6 | air |  |
| 5 | infinity | 0.11 | air | stop |
| 6 | 0.884 | 0.44 | 1.7433 / 49.3 | element 3, asphere |
| 7 | -3.817 | 0.1 | 1.60342 / 38 | element 4 |
| 8 | 0.715 | 0.09 | air |  |
| 9 | 2.243 | 0.09 | 1.698947 / 30.1 | element 5 |
| 10 | 0.828 | 0.31 | 1.603112 / 60.6 | element 6 |
| 11 | -3.729 | 0.77 | air |  |
| 12 | 2.648 | 0.21 | 1.603112 / 60.6 | element 7 |
| 13 | 44.247 | 0.43 | air |  |
| 14 | infinity | 0.44 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.339516 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.3 | 1.1888E-01 | 8.30828E-02 | -2.46182E-01 | 3.32011E-01 | -1.68932E-01 |
| 6 | -0.0946702 | -7.14402E-02 | -3.93806E-02 | -9.10926E-02 | -4.05399E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
