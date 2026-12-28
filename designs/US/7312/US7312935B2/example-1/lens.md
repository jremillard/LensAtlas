# Camera lens, 8 elements, 51.8 mm, f/1.41

- lens: US7312935B2/example-1
- source: US7312935B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.8
- f_number: 1.41
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 8 elements with spherical surfaces only. The focal length is 51.8 mm at f/1.41,
with a half field of 22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.846 | 4.74 | 1.8388 / 44.3 | element 1 |
| 2 | 1059.047 | 1.5 | air |  |
| 3 | 30.372 | 3.56 | 1.885 / 41 | element 2 |
| 4 | 49.954 | 1.71 | air |  |
| 5 | 132.86 | 4.99 | 1.6766 / 29.9 | element 3 |
| 6 | 19.377 | 7.49 | air |  |
| 7 | infinity | 8.19 | air | stop |
| 8 | -17.653 | 1.8 | 1.8442 / 23.5 | element 4 |
| 9 | -149.083 | 3.91 | 1.6604 / 56.8 | element 5 |
| 10 | -31.705 | 1 | 1.6356 / 22.7 | element 6 |
| 11 | -26.006 | 0.15 | air |  |
| 12 | -124.728 | 4.66 | 1.8813 / 41.2 | element 7 |
| 13 | -30.469 | 0.15 | air |  |
| 14 | 104.212 | 3.29 | 1.78 / 50 | element 8 |
| 15 | -226.181 | 37.497595 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.8 | mm | 0.207 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
