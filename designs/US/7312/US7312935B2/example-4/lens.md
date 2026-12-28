# Camera lens, 8 elements, 51.8 mm, f/1.41

- lens: US7312935B2/example-4
- source: US7312935B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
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
| 1 | 51.799 | 4.98 | 1.78 / 50 | element 1 |
| 2 | 1318.972 | 0.15 | air |  |
| 3 | 30.962 | 3.67 | 1.885 / 41 | element 2 |
| 4 | 51.048 | 1.69 | air |  |
| 5 | 121.19 | 5 | 1.646 / 32.2 | element 3 |
| 6 | 19.013 | 8.55 | air |  |
| 7 | infinity | 8.77 | air | stop |
| 8 | -18.27 | 2.31 | 1.8573 / 25.8 | element 4 |
| 9 | -1074.998 | 1 | 1.5912 / 31.7 | element 5 |
| 10 | -92.496 | 4.65 | 1.78 / 50 | element 6 |
| 11 | -28.842 | 0.15 | air |  |
| 12 | -152.856 | 4.75 | 1.8285 / 45.1 | element 7 |
| 13 | -31.109 | 0.15 | air |  |
| 14 | 92.675 | 3.4 | 1.78 / 50 | element 8 |
| 15 | -412.0039 | 37.498884 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.8 | mm | 0.207 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
