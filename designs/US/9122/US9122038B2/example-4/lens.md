# Camera lens, 13 elements, 1 mm, f/1.9

- lens: US9122038B2/example-4
- source: US9122038B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has
13 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
24.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.63366 | 0.11181 | 1.7725 / 49.6 | element 1 |
| 2 | -20.71973 | 0.01285 | air |  |
| 3 | 1.18288 | 0.05226 | 1.51633 / 64.14 | element 2 |
| 4 | 0.69925 | 0.34507 | air |  |
| 5 | -2.11102 | 0.04569 | 1.48749 / 70.23 | element 3 |
| 6 | 1.08753 | 0.08186 | air |  |
| 7 | 1.97066 | 0.04 | 1.51633 / 64.14 | element 4 |
| 8 | 1.16296 | 0.09734 | air |  |
| 9 | 2.34112 | 0.38011 | 1.755 / 52.32 | element 5 |
| 10 | -2.31413 | 0.11942 | air |  |
| 11 | infinity | 0.05711 | air |  |
| 12 | 0.89782 | 0.23604 | 1.7725 / 49.6 | element 6 |
| 13 | -1.172 | 0.03608 | 1.59551 / 39.24 | element 7 |
| 14 | 0.74388 | 0.18409 | air |  |
| 15 | infinity | 0.382 | air | stop |
| 16 | -4.65863 | 0.07211 | 1.71299 / 53.87 | element 8 |
| 17 | -1.21902 | 0.0708 | air |  |
| 18 | -0.57366 | 0.03897 | 1.59551 / 39.24 | element 9 |
| 19 | 1.67253 | 0.31349 | 1.497 / 81.54 | element 10 |
| 20 | -0.74806 | 0.00571 | air |  |
| 21 | 59.26118 | 0.09571 | 1.618 / 63.33 | element 11 |
| 22 | -2.01957 | 0.00571 | air |  |
| 23 | 5.53018 | 0.04504 | 1.59551 / 39.24 | element 12 |
| 24 | 1.61864 | 0.14037 | 1.755 / 52.32 | element 13 |
| 25 | -6.4185 | 0.89209 | air |  |
| 26 | infinity | 0.10851 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.05713 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
