# Camera lens, 8 elements, 15.88 mm, f/2.04

- lens: US9638891B2/example-10
- source: US9638891B2
- example: Example 10, TABLE-US-00019 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.88
- f_number: 2.04
- half_field_deg: 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 8
elements with spherical surfaces only. The focal length is 15.88 mm at f/2.04, with a half field of
13.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.55868 | 2.858 | 1.51633 / 64.14 | element 1 |
| 2 | -82.82219 | 0.155 | air |  |
| 3 | 10.81899 | 3.634 | 1.48749 / 70.24 | element 2 |
| 4 | 5.8572 | 5.16 | air |  |
| 5 | -7.29362 | 0.804 | 1.52249 / 59.83 | element 3 |
| 6 | 16.99499 | 0.791 | air |  |
| 7 | infinity | 3.075 | 1.71299 / 53.87 | element 4 |
| 8 | -11.29784 | 1.5 | air |  |
| 9 | infinity | 1.822 | air | stop |
| 10 | -240.00265 | 3.396 | 1.62041 / 60.29 | element 5 |
| 11 | -8.1992 | 3.088 | 1.84666 / 23.78 | element 6 |
| 12 | -11.62639 | 0.1 | air |  |
| 13 | 18.03886 | 0.81 | 1.64769 / 33.79 | element 7 |
| 14 | 8.75382 | 3.242 | 1.497 / 81.54 | element 8 |
| 15 | -239.97701 | 14.835 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.895 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.88 | mm | 0.0635 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
