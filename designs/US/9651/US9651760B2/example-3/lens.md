# Telephoto lens, 12 elements, 100 mm, f/1.9

- lens: US9651760B2/example-3
- source: US9651760B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 5.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 100 mm at f/1.9, with a half field
of 5.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.9995 | 6.7523 | 1.48749 / 70.24 | element 1 |
| 2 | 297.4701 | 0.0555 | air |  |
| 3 | 100.9196 | 6.7584 | 1.84666 / 23.78 | element 2 |
| 4 | 958.468 | 0.3938 | air |  |
| 5 | 52.412 | 10.6602 | 1.497 / 81.54 | element 3 |
| 6 | -236.6176 | 3.8971 | 1.95375 / 32.32 | element 4 |
| 7 | 107.3771 | 2.099 | air |  |
| 8 | 88.4282 | 3.2539 | 1.80518 / 25.42 | element 5 |
| 9 | 35.2729 | 7.1969 | 1.53775 / 74.7 | element 6 |
| 10 | 525.8297 | 1.12 | air |  |
| 11 | -937.0024 | 3.488 | 1.497 / 81.54 | element 7 |
| 12 | 39.005 | 12.27 | air |  |
| 13 | infinity | 0.4407 | air | stop |
| 14 | 46.9427 | 3.9251 | 1.7847 / 26.29 | element 8 |
| 15 | 23.2143 | 6.6928 | 1.53775 / 74.7 | element 9 |
| 16 | -133.1981 | 2.1155 | air |  |
| 17 | 90.2737 | 5.5514 | 1.92286 / 18.9 | element 10 |
| 18 | -31.7692 | 8.1193 | 1.76182 / 26.52 | element 11 |
| 19 | 19.9274 | 8.3507 | air |  |
| 20 | 23.1865 | 8.3507 | 1.68893 / 31.07 | element 12 |
| 21 | 39.8334 | 12.6706 | air |  |
| 22 | infinity | 1.1134 | 1.51633 / 64.14 |  |
| 23 | infinity | 3.2942 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
