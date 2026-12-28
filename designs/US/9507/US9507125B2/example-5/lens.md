# Miniature camera lens, 7 elements, 7.468 mm, f/2.6

- lens: US9507125B2/example-5
- source: US9507125B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.468
- f_number: 2.6
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.468 mm at f/2.6, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.438 | 0.583 | 1.5438 / 55.57 | element 1, asphere |
| 2 | -81.371 | 0.078 | air | asphere |
| 3 | infinity | 0.181 | air | stop |
| 4 | -8.429 | 0.471 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -6.404 | 0.018 | air | asphere |
| 6 | 4.954 | 0.457 | 1.6349 / 23.97 | element 3, asphere |
| 7 | 2.639 | 0.326 | air | asphere |
| 8 | 7.86 | 0.608 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -13.1 | 1.013 | air | asphere |
| 10 | -2.514 | 1.211 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.409 | 0.018 | air | asphere |
| 12 | 6.622 | 1.401 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 4.469 | 0.998 | air | asphere |
| 14 | -18.3113 | 1.067 | 1.5438 / 55.57 | element 7, asphere |
| 15 | 9.054 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.673E-03 | -1.785E-03 | -1.141E-04 | 0 | 0 | 0 | 0 |
| 2 | 0 | -6.387E-03 | 6.113E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 7.637E-03 | -1.213E-03 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 1.841E-03 | -1.413E-03 | -1.383E-03 | 3.647E-04 | 0 | 0 | 0 |
| 6 | -31.07 | -8.302E-03 | -2.961E-04 | 2.601E-04 | 1.128E-04 | 0 | 0 | 0 |
| 7 | -6.796 | -1.43E-03 | 1.611E-03 | 6.243E-05 | -9.977E-05 | 4.021E-05 | -3.481E-06 | 0 |
| 8 | 0 | -9.968E-04 | 1.488E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 4.1E-03 | 1.709E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 1.785E-02 | -7.718E-04 | 5.114E-05 | 0 | 0 | 0 | 0 |
| 11 | -0.9697 | -4.443E-04 | 2.441E-04 | -1.432E-04 | 0 | 0 | 0 | 0 |
| 12 | 0 | -1.662E-02 | 4.257E-04 | -7.566E-05 | 0 | 0 | 0 | 0 |
| 13 | 0 | -1.31E-02 | 3.605E-04 | -1.398E-05 | -8.723E-09 | 0 | 0 | 0 |
| 14 | 0 | -5.71E-03 | 1.947E-04 | 0 | 0 | 0 | 0 | 0 |
| 15 | 0 | -9.278E-03 | 3.01E-04 | -3.688E-06 | -7.926E-08 | 4.322E-09 | 4.944E-11 | -3.757E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.468 | mm | 0.0299 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 5.99 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
