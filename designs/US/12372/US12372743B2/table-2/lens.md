# Camera lens, 13 elements, 16.01 mm, f/1.6

- lens: US12372743B2/table-2
- source: US12372743B2
- example: Table 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.01
- f_number: 1.6
- half_field_deg: 26.86
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Optical system and imaging device". It has 13
elements with spherical surfaces only. The focal length is 16.01 mm at f/1.6, with a half field of
26.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.695 | 5.679 | 1.804 / 46.53 | element 1 |
| 2 | -3182.289 | 0.38 | air |  |
| 3 | 122.771 | 1.4 | 1.5163 / 64.14 | element 2 |
| 4 | 13.804 | 6.287 | air |  |
| 5 | -47.382 | 1.2 | 1.9229 / 18.9 | element 3 |
| 6 | 19.501 | 7.665 | air |  |
| 7 | -88.131 | 1.2 | 1.5163 / 64.14 | element 4 |
| 8 | 29.255 | 6.385 | 1.7995 / 42.22 | element 5 |
| 9 | -29.201 | 2.742 | air |  |
| 10 | 25.387 | 5.4 | 1.8929 / 20.36 | element 6 |
| 11 | 80.878 | 9.028 | air |  |
| 12 | infinity | 2.625 | air | stop |
| 13 | -43.464 | 1 | 1.738 / 32.33 | element 7 |
| 14 | 15.414 | 4.872 | 1.497 / 81.54 | element 8 |
| 15 | -25.594 | 0.4 | air |  |
| 16 | 200 | 4.287 | 1.497 / 81.54 | element 9 |
| 17 | -12.5 | 1 | 1.8929 / 20.36 | element 10 |
| 18 | -26.107 | 0.2 | air |  |
| 19 | 42.31 | 5.048 | 1.5952 / 67.73 | element 11 |
| 20 | -12.839 | 1 | 1.5174 / 52.2 | element 12 |
| 21 | 19.708 | 1.326 | air |  |
| 22 | 27.166 | 2.922 | 1.9037 / 31.34 | element 13 |
| 23 | -141.413 | 17.79 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.01 | mm | 0.064 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
