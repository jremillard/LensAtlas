# Camera lens, 8 elements, 12.013 mm, f/1.83

- lens: US9638891B2/example-8
- source: US9638891B2
- example: Example 8, TABLE-US-00015 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.013
- f_number: 1.83
- half_field_deg: 18.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 12.013 mm at f/1.83, with a half field of
18.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.12024 | 2.393 | 1.51633 / 64.14 | element 1 |
| 2 | -34.52595 | 0.1 | air |  |
| 3 | 9.57591 | 2.13 | 1.48749 / 70.24 | element 2 |
| 4 | 5.97897 | 5.02 | air |  |
| 5 | -7.21336 | 3.227 | 1.52249 / 59.83 | element 3 |
| 6 | 17.11519 | 0.958 | air |  |
| 7 | -136.87545 | 2.174 | 1.7725 / 49.6 | element 4 |
| 8 | -12.8832 | 1.5 | air |  |
| 9 | infinity | 1.766 | air | stop |
| 10 | 52.27022 | 3.287 | 1.62041 / 60.29 | element 5 |
| 11 | -9.15815 | 3.8 | 1.69895 / 30.13 | element 6 |
| 12 | -13.59572 | 0.1 | air |  |
| 13 | 16.41569 | 2.577 | 1.80518 / 25.42 | element 7 |
| 14 | 8.51109 | 4.5 | 1.497 / 81.54 | element 8 |
| 15 | -62.21834 | 5 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 7.66 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.013 | mm | 0.0481 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
