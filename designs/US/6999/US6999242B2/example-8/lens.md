# Camera lens, 6 elements, 6.24 mm, f/2.7

- lens: US6999242B2/example-8
- source: US6999242B2
- example: Numerical Example 8, TABLE-US-00023 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.24
- f_number: 2.7
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.24 mm at f/2.7, with a half
field of 27.7 degrees.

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
- Half field: 27.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -408.296 | 1.3 | 1.7725 / 49.6 | element 1 |
| 2 | 5.731 | 1.11 | air | asphere |
| 3 | 6.705 | 2 | 1.84666 / 23.8 | element 2 |
| 4 | 9.956 | 6.61 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 37.724 | 1.6 | 1.6968 / 55.5 | element 3, asphere |
| 7 | -11.263 | 0.15 | air |  |
| 8 | 4.068 | 1.9 | 1.6968 / 55.5 | element 4, asphere |
| 9 | -10.353 | 0.5 | 1.64769 / 33.8 | element 5 |
| 10 | 3.02 | 4.3 | air |  |
| 11 | 130.261 | 1.8 | 1.60311 / 60.6 | element 6, asphere |
| 12 | -8.133 | 1.75 | air |  |
| 13 | infinity | 2.7 | 1.51633 / 64.2 |  |
| 14 | infinity | 1.16997 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.98834 | 1.10448E-03 | 6.36136E-06 | -1.55169E-07 |
| 6 | -110.342 | -1.46479E-04 | 2.09594E-05 | -3.06969E-06 |
| 8 | -0.330676 | 4.58158E-04 | 3.2558E-06 | 2.67999E-06 |
| 11 | 0 | -9.13704E-04 | 2.07821E-05 | -7.46835E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.025 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
