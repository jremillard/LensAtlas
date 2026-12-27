# Camera lens, 9 elements, 85 mm, f/1.8

- lens: US8427762B2/example-2
- source: US8427762B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 85
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the optical system". It has 9 elements with spherical surfaces only. The focal length is
85 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.977 | 2.36 | 1.84666 / 23.9 | element 1 |
| 2 | 1560.254 | 0.2 | air |  |
| 3 | 47.954 | 7.17 | 1.56907 / 71.3 | element 2 |
| 4 | 1255.15 | 0.15 | air |  |
| 5 | 32.139 | 7.6 | 1.56907 / 71.3 | element 3 |
| 6 | 226.918 | 0.15 | air |  |
| 7 | 369.606 | 1.88 | 1.71736 / 29.5 | element 4 |
| 8 | 27.048 | 8.52 | air |  |
| 9 | infinity | 3.82 | air | stop |
| 10 | -72.482 | 2.06 | 1.84666 / 23.9 | element 5 |
| 11 | -38.716 | 1.34 | 1.53172 / 48.8 | element 6 |
| 12 | 37.918 | 16.56 | air |  |
| 13 | -226.944 | 1.64 | 1.71736 / 29.5 | element 7 |
| 14 | 34.288 | 11.2 | 1.804 / 46.6 | element 8 |
| 15 | -820.164 | 0.49 | air |  |
| 16 | 70.556 | 5.53 | 1.83481 / 42.7 | element 9 |
| 17 | -118.727 | 42.34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85 | mm | 0.34 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.34 | mm | 0.169 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
