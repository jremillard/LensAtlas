# Camera lens, 13 elements, 16 mm, f/1.6

- lens: US12372743B2/table-3
- source: US12372743B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 1.6
- half_field_deg: 26.36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Tamron Co., Ltd. from the patent "Optical system and imaging device". It has 13
elements with spherical surfaces only. The focal length is 16 mm at f/1.6, with a half field of
26.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.6 | 5.526 | 1.804 / 46.53 | element 1 |
| 2 | -3183.846 | 0.38 | air |  |
| 3 | 122.865 | 1.4 | 1.5163 / 64.14 | element 2 |
| 4 | 13.764 | 6.317 | air |  |
| 5 | -47.14 | 1.2 | 1.9229 / 18.9 | element 3 |
| 6 | 19.673 | 7.605 | air |  |
| 7 | -87.937 | 1.2 | 1.5163 / 64.14 | element 4 |
| 8 | 29.255 | 6.357 | 1.7995 / 42.22 | element 5 |
| 9 | -29.338 | 2.863 | air |  |
| 10 | 25.625 | 5.4 | 1.8929 / 20.36 | element 6 |
| 11 | 83.743 | 9.155 | air |  |
| 12 | infinity | 2.625 | air | stop |
| 13 | -42.892 | 1 | 1.738 / 32.33 | element 7 |
| 14 | 15.814 | 4.872 | 1.497 / 81.54 | element 8 |
| 15 | -25.453 | 0.4 | air |  |
| 16 | 200 | 4.287 | 1.497 / 81.54 | element 9 |
| 17 | -12.493 | 1 | 1.8929 / 20.36 | element 10 |
| 18 | -26.273 | 0.2 | air |  |
| 19 | 41.159 | 5.048 | 1.5952 / 67.73 | element 11 |
| 20 | -12.948 | 1 | 1.5174 / 52.2 | element 12 |
| 21 | 19.477 | 1.326 | air |  |
| 22 | 27.026 | 2.922 | 1.9037 / 31.34 | element 13 |
| 23 | -142.591 | 17.773 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
