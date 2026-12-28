# Camera lens, 15 elements, 1 mm, f/1.91

- lens: US9470873B2/example-2
- source: US9470873B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.91
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements with spherical surfaces only. The focal length is 1 mm at f/1.91, with a half field of
29.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.37287 | 0.1793 | 1.83481 / 42.73 | element 1 |
| 2 | -46.72174 | 0.0069 | air |  |
| 3 | 1.58542 | 0.076 | 1.497 / 81.54 | element 2 |
| 4 | 0.72283 | 0.3232 | air |  |
| 5 | -2.5994 | 0.0518 | 1.84661 / 23.78 | element 3 |
| 6 | 1.13076 | 0.321 | air |  |
| 7 | -2.75548 | 0.2671 | 1.90366 / 31.32 | element 4 |
| 8 | -1.5287 | 0.1449 | air |  |
| 9 | 1.33416 | 0.1899 | 1.90366 / 31.32 | element 5 |
| 10 | 19.39212 | 0.2145 | air |  |
| 11 | -4.61895 | 0.0518 | 1.54814 / 45.79 | element 6 |
| 12 | 1.84686 | 0.1191 | air |  |
| 13 | -1.38631 | 0.0518 | 1.90366 / 31.32 | element 7 |
| 14 | -4.19589 | 0.104 | 1.497 / 81.54 | element 8 |
| 15 | -1.49515 | 0.0069 | air |  |
| 16 | -24.7822 | 0.0579 | 1.71299 / 53.87 | element 9 |
| 17 | -4.06038 | 0.0967 | 1.84661 / 23.78 | element 10 |
| 18 | -1.78008 | 0.0794 | air |  |
| 19 | infinity | 0.2305 | air | stop |
| 20 | 2.99508 | 0.1082 | 1.804 / 46.57 | element 11 |
| 21 | -7.65353 | 0.17 | air |  |
| 22 | 5.54483 | 0.0414 | 1.62588 / 35.7 | element 12 |
| 23 | 1.07242 | 0.067 | air |  |
| 24 | 2.88794 | 0.335 | 1.497 / 81.54 | element 13 |
| 25 | -0.63308 | 0.0622 | 1.84661 / 23.78 | element 14 |
| 26 | -1.49754 | 0.3705 | air |  |
| 27 | 24.94631 | 0.2107 | 1.71299 / 53.87 | element 15 |
| 28 | -1.462 | 0.8781 | air |  |
| 29 | infinity | 0.0794 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.2622 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
