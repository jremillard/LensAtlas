# Camera lens, 9 elements, 86 mm, f/1.44

- lens: US7924511B2/example-3
- source: US7924511B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86
- f_number: 1.44
- half_field_deg: 14.19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, method for focusing, and imaging
apparatus equipped therewith". It has 9 elements with spherical surfaces only. The focal length is
86 mm at f/1.44, with a half field of 14.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.8417 | 11.2 | 1.603 / 65.47 | element 1 |
| 2 | 448.8233 | 0.1 | air |  |
| 3 | 44.0159 | 7.6 | 1.804 / 46.58 | element 2 |
| 4 | 67.5908 | 4.64 | air |  |
| 5 | 204.7044 | 2.3 | 1.6727 / 32.11 | element 3 |
| 6 | 28.5061 | 10.7 | air |  |
| 7 | infinity | 13.60145 | air | stop |
| 8 | 44.3052 | 4.2 | 1.83481 / 42.72 | element 4 |
| 9 | 701.4073 | 2.5 | air |  |
| 10 | -84.1675 | 1.5 | 1.62004 / 36.3 | element 5 |
| 11 | 40.6158 | 7 | air |  |
| 12 | -34.0106 | 1.5 | 1.6727 / 32.11 | element 6 |
| 13 | -156.805 | 7.6 | 1.83481 / 42.72 | element 7 |
| 14 | -43.4693 | 0.1 | air |  |
| 15 | 97.7847 | 3.6 | 1.6968 / 55.52 | element 8 |
| 16 | -81.5801 | 2.09728 | air |  |
| 17 | 329.9899 | 2 | 1.7725 / 49.61 | element 9 |
| 18 | 780.7371 | 38.120296 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86 | mm | 0.344 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.12 | mm | 0.152 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.19 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
