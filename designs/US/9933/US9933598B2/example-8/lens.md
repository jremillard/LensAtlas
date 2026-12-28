# Wide-angle lens, 6 elements, 3.42 mm, f/2.3

- lens: US9933598B2/example-8
- source: US9933598B2
- example: Example 8, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.3
- half_field_deg: 63.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements with spherical surfaces only. The focal length is 3.42 mm at f/2.3, with a half field
of 63.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.551 | 1 | 1.804 / 46.58 | element 1 |
| 2 | 3.2415 | 1.0806 | air |  |
| 3 | 8.1024 | 0.8 | 1.51633 / 64.14 | element 2 |
| 4 | 4.1808 | 0.5767 | air |  |
| 5 | 8.8517 | 1.1726 | 1.834 / 37.16 | element 3 |
| 6 | -51.6102 | 1.8086 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -174.1857 | 2.293 | 1.755 / 52.32 | element 4 |
| 9 | -5.9974 | 1.488 | air |  |
| 10 | 7.4624 | 2.4769 | 1.62041 / 60.29 | element 5 |
| 11 | -4.381 | 0 | air |  |
| 12 | -4.3811 | 1 | 1.92286 / 18.9 | element 6 |
| 13 | -12.9492 | 5.1607 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
