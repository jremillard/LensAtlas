# Camera lens, 6 elements, 8.384 mm, f/2.78

- lens: US10690893B2/example-4
- source: US10690893B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.384
- f_number: 2.78
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 8.384 mm at f/2.78, with a half field of
37.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.9235 | 2 | 1.84999 / 43 | element 1 |
| 2 | 5.53636 | 3.211 | air |  |
| 3 | -229.19617 | 4 | 1.68117 / 34.06 | element 2 |
| 4 | 9.90439 | 1.082 | air |  |
| 5 | 31.73499 | 8.443 | 1.53726 / 56.41 | element 3 |
| 6 | -8.49124 | 3.101 | air |  |
| 7 | infinity | 10.084 | air | stop |
| 8 | 376.68267 | 6.291 | 1.59522 / 67.73 | element 4 |
| 9 | -21.9451 | 8.48 | air |  |
| 10 | 23.81866 | 4.878 | 1.62358 / 60.25 | element 5 |
| 11 | -13.45204 | 0.2 | air |  |
| 12 | -12.93746 | 1.253 | 1.95906 / 17.47 | element 6 |
| 13 | -30.44913 | 5 | air |  |
| 14 | infinity | 1 | 1.51633 / 64.14 |  |
| 15 | infinity | 5.345 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.384 | mm | 0.0335 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.005 | mm | 0.044 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
