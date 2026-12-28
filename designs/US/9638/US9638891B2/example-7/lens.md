# Camera lens, 8 elements, 12.011 mm, f/1.84

- lens: US9638891B2/example-7
- source: US9638891B2
- example: Example 7, TABLE-US-00013 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.011
- f_number: 1.84
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 12.011 mm at f/1.84, with a half field of
18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.86069 | 3.992 | 1.51633 / 64.14 | element 1 |
| 2 | -63.52624 | 0.17 | air |  |
| 3 | 11.17338 | 2.019 | 1.48749 / 70.24 | element 2 |
| 4 | 5.94715 | 4.871 | air |  |
| 5 | -7.47127 | 2.475 | 1.52249 / 59.83 | element 3 |
| 6 | 15.29695 | 0.839 | air |  |
| 7 | infinity | 3.534 | 1.71299 / 53.87 | element 4 |
| 8 | -13.04438 | 1.503 | air |  |
| 9 | infinity | 2.252 | air | stop |
| 10 | 85.81249 | 3.709 | 1.62041 / 60.29 | element 5 |
| 11 | -9.45564 | 3 | 1.82992 / 23.68 | element 6 |
| 12 | -13.2544 | 0.1 | air |  |
| 13 | 15.793 | 3.08 | 1.71686 / 29.42 | element 7 |
| 14 | 7.87119 | 3.714 | 1.497 / 81.54 | element 8 |
| 15 | -62.13155 | 11.87 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.893 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.011 | mm | 0.048 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
