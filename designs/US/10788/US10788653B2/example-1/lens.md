# Camera lens, 11 elements, 36.013 mm, f/2.72

- lens: US10788653B2/example-1
- source: US10788653B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.013
- f_number: 2.72
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 36.013 mm at f/2.72, with a half field
of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.89274 | 3.435 | 1.51999 / 64.23 | element 1 |
| 2 | -91.36596 | 0.2 | air |  |
| 3 | 19.964 | 2.476 | 1.79585 / 25.21 | element 2 |
| 4 | 31.99641 | 1.01 | 1.51999 / 64.23 | element 3 |
| 5 | 11.53491 | 7.781 | air |  |
| 6 | infinity | 5.177 | air | stop |
| 7 | -11.2727 | 3.731 | 1.73379 / 31.54 | element 4 |
| 8 | 151.21396 | 6.01 | 1.53775 / 74.7 | element 5 |
| 9 | -17.96795 | 0.2 | air |  |
| 10 | -91.95969 | 3.453 | 1.59522 / 67.73 | element 6 |
| 11 | -20.4859 | 0.2 | air |  |
| 12 | 79.82503 | 2.601 | 1.71152 / 55.92 | element 7 |
| 13 | -85.68681 | 0.2 | air |  |
| 14 | 28.17225 | 2.632 | 1.68207 / 57.4 | element 8 |
| 15 | 86.89963 | 3.083 | air |  |
| 16 | 109.40601 | 1 | 1.84999 / 28.91 | element 9 |
| 17 | 15.10055 | 4.914 | air |  |
| 18 | 77.82159 | 6 | 1.85001 / 22.5 | element 10 |
| 19 | -84.59731 | 8.155 | air |  |
| 20 | -23.53324 | 6 | 1.68437 / 38.46 | element 11 |
| 21 | -18.19205 | 10 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 6.105 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.013 | mm | 0.144 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 16.764 | mm | 0.0671 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
