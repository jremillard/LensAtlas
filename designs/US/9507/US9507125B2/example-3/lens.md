# Miniature camera lens, 7 elements, 7.51 mm, f/2.6

- lens: US9507125B2/example-3
- source: US9507125B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.51
- f_number: 2.6
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.51 mm at f/2.6, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.135 | 0.468 | 1.5438 / 55.57 | element 1, asphere |
| 2 | 8.081 | 0.237 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 9.482 | 0.504 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -22.482 | 0.018 | air | asphere |
| 6 | 5.24 | 0.531 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.805 | 0.385 | air | asphere |
| 8 | 13.532 | 0.577 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -8.307 | 0.931 | air | asphere |
| 10 | -2.499 | 1.525 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.502 | 0.02 | air | asphere |
| 12 | 5.829 | 1.256 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 4.686 | 0.852 | air | asphere |
| 14 | 42.9885 | 1.003 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 6.076 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.175 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.543E-03 | -8.319E-04 | -2.061E-04 | 0 | 0 | 0 | 0 |
| 2 | 0 | -5.877E-03 | -1.569E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 3.955E-03 | -7.688E-04 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 3.611E-03 | -2.045E-03 | -1.205E-03 | 3.101E-04 | 0 | 0 | 0 |
| 6 | -25.24 | -6.488E-03 | -9.311E-04 | -1.79E-04 | 1.416E-04 | 0 | 0 | 0 |
| 7 | -6.329 | -2.996E-03 | 3.512E-04 | 1.065E-04 | -6.606E-05 | 2.286E-05 | -3.032E-06 | 0 |
| 8 | 0 | 1.251E-03 | 9.098E-04 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 7.155E-03 | 2.436E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.606E-02 | -1.064E-04 | 2.067E-04 | 0 | 0 | 0 | 0 |
| 11 | -0.9535 | 2.462E-05 | 8.496E-05 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.209E-02 | 1.609E-04 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | -9.586E-03 | 1.332E-06 | 8.035E-06 | -4.396E-07 | 0 | 0 | 0 |
| 14 | 0 | -7.462E-03 | 2.137E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -1.15E-02 | 4.407E-04 | -6.069E-06 | -1.892E-07 | 5.041E-09 | 1.425E-10 | -4.42E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.51 | mm | 0.03 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.7 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.85597): the printed half field 37.7 deg gives 5.86 by
  calculation; the patent prints ih=5.99 (the common sensor half diagonal) in every example.
