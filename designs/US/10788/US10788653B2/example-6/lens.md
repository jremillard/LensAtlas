# Camera lens, 6 elements, 25.512 mm, f/2.83

- lens: US10788653B2/example-6
- source: US10788653B2
- example: Example 6, TABLE-US-00011 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.512
- f_number: 2.83
- half_field_deg: 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 25.512 mm at f/2.83, with a half field of
12.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.805 | air | stop |
| 2 | -10.09399 | 1.025 | 1.57927 / 40.14 | element 1 |
| 3 | 32.03424 | 1.204 | air |  |
| 4 | -56.97976 | 2.527 | 1.8218 / 45.82 | element 2 |
| 5 | -16.50326 | 0.2 | air |  |
| 6 | 35.91542 | 3.578 | 1.702 / 56.4 | element 3 |
| 7 | -25.72621 | 0.2 | air |  |
| 8 | 30.30771 | 4.873 | 1.60298 / 61.04 | element 4 |
| 9 | -39.17185 | 5.293 | air |  |
| 10 | -65.61842 | 1 | 1.82407 / 23.83 | element 5 |
| 11 | 13.0888 | 9.775 | air |  |
| 12 | 70.4042 | 3.235 | 1.85 / 41.31 | element 6 |
| 13 | -28.01034 | 10 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.86 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.512 | mm | 0.102 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 11.52 | mm | 0.0461 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
