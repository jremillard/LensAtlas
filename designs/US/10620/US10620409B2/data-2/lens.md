# Camera lens, 12 elements, 18.53 mm, f/1.4

- lens: US10620409B2/data-2
- source: US10620409B2
- example: Numerical Value Data 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.53
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
including the same". It has 12 elements with spherical surfaces only. The focal length is 18.53 mm
at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.86 | 10 | 1.741 / 52.64 | element 1 |
| 2 | -51.07 | 1 | 1.6485 / 53.02 | element 2 |
| 3 | 13.249 | 3.26 | air |  |
| 4 | -117.854 | 1 | 1.6485 / 53.02 | element 3 |
| 5 | 16.15 | 1.92 | air |  |
| 6 | 139.885 | 5 | 1.79952 / 42.23 | element 4 |
| 7 | -26.679 | 2.64 | air |  |
| 8 | -14.086 | 7 | 1.757 / 47.82 | element 5 |
| 9 | -17.407 | 6 | air |  |
| 10 | infinity | 0.97 | air | stop |
| 11 | 42.208 | 3 | 1.51633 / 64.14 | element 6 |
| 12 | 22.786 | 7.96 | air |  |
| 13 | 49.524 | 10 | 1.497 / 81.55 | element 7 |
| 14 | -23.795 | 0.15 | air |  |
| 15 | 93.809 | 1 | 1.6134 / 44.27 | element 8 |
| 16 | 22.796 | 10 | 1.497 / 81.55 | element 9 |
| 17 | -19.427 | 1 | 1.6134 / 44.27 | element 10 |
| 18 | -58.668 | 0.15 | air |  |
| 19 | 30.859 | 1 | 1.64 / 60.08 | element 11 |
| 20 | 16.853 | 9.45 | 1.497 / 81.55 | element 12 |
| 21 | -330.628 | 0.5 | air |  |
| 22 | infinity | 24 | 1.51633 / 64.14 |  |
| 23 | infinity | 1 | air |  |
| 24 | infinity | 1 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.53 | mm | 0.0741 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 19.1 | mm | 0.0764 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 8 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 19.017): printed BF 19.10 does not equal the table's back
  spaces (0.50+24/1.51633+1+1/1.51633+1 = 18.99; paraxial 19.02).
