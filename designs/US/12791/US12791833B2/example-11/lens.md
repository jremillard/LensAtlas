# Camera lens, 11 elements, 8.23 mm, f/5.61

- lens: US12791833B2/example-11
- source: US12791833B2
- example: Example 11, TABLE-US-00024 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.23
- f_number: 5.61
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 8.23 mm at f/5.61, with a half field
of 35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4445 | 1.2741 | 1.95375 / 32.32 | element 1 |
| 2 | 5.4447 | 1.4197 | air |  |
| 3 | 17.9765 | 1 | 1.95375 / 32.32 | element 2 |
| 4 | 7.5935 | 1.0201 | air |  |
| 5 | -76.7417 | 1.0098 | 1.59522 / 67.73 | element 3 |
| 6 | 6.1781 | 3.5243 | 1.8515 / 40.78 | element 4 |
| 7 | -14.2078 | 0.0999 | air |  |
| 8 | 12.502 | 1.0002 | 1.497 / 81.54 | element 5 |
| 9 | 3.6118 | 0.8849 | air |  |
| 10 | 5.2994 | 2.0074 | 1.8515 / 40.78 | element 6 |
| 11 | 7.9428 | 1.255 | air |  |
| 12 | infinity | 0.4998 | air | stop |
| 13 | 232.0857 | 2.4626 | 1.72916 / 54.68 | element 7 |
| 14 | -7.0088 | 0.4415 | air |  |
| 15 | 25.762 | 0.9998 | 1.80809 / 22.76 | element 8 |
| 16 | 8.1509 | 1.3376 | air |  |
| 17 | 15.2772 | 4.2508 | 1.497 / 81.54 | element 9 |
| 18 | -6.9194 | 0.7498 | 1.89286 / 20.36 | element 10 |
| 19 | -13.0367 | 2.4647 | air |  |
| 20 | 58.1807 | 2.4449 | 1.89286 / 20.36 | element 11 |
| 21 | -33.917 | 0 | air |  |
| 22 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 6.1598 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.23 | mm | 0.0329 | printed | TABLE-US-00024 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.15 | mm | 0.0286 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
