# Camera lens, 7 elements, 50.02 mm, f/2

- lens: US8953260B2/embodiment-3
- source: US8953260B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.02
- f_number: 2
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Telephoto lens system". It has 7
elements with spherical surfaces only. The focal length is 50.02 mm at f/2, with a half field of 16
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.922 | 1 | 1.83208 / 22.9 | element 1 |
| 2 | 22.33 | 0.48 | air |  |
| 3 | 23.306 | 5.89 | 1.763917 / 47.9 | element 2 |
| 4 | -368.292 | 0.1 | air |  |
| 5 | 20.718 | 3.94 | 1.487 / 70.5 | element 3 |
| 6 | 29.56 | 4.15 | air |  |
| 7 | -137.854 | 1 | 1.617998 / 63.4 | element 4 |
| 8 | 18.699 | 6.32 | air |  |
| 9 | infinity | 11.2 | air | stop in the patent, stop |
| 10 | 56.437 | 3.47 | 1.774319 / 70 | element 5 |
| 11 | -44.083 | 0.1 | air |  |
| 12 | 98.217 | 2.92 | 1.812801 / 44.1 | element 6 |
| 13 | -52.506 | 3.03 | air |  |
| 14 | -33.398 | 1 | 1.786907 / 24.2 | element 7 |
| 15 | 69.168 | 21.21 | air |  |
| 16 | infinity | 2.8 | 1.516798 / 64.2 |  |
| 17 | infinity | 0.12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.02 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
