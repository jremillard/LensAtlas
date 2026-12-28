# Camera lens, 11 elements, 6.26 mm, f/5.6

- lens: US12791833B2/example-5
- source: US12791833B2
- example: Example 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 5.6
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 6.26 mm at f/5.6, with a half field of
36.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.9692 | 0.9998 | 1.84666 / 23.78 | element 1 |
| 2 | 4.9528 | 1.0469 | air |  |
| 3 | 12.2218 | 0.9998 | 1.83481 / 42.74 | element 2 |
| 4 | 5.1113 | 1.1612 | air |  |
| 5 | -33.9622 | 1.0102 | 1.497 / 81.54 | element 3 |
| 6 | 5.2598 | 3.3392 | 1.8919 / 37.13 | element 4 |
| 7 | -15.629 | 0.2901 | air |  |
| 8 | 22.0313 | 0.9999 | 1.69895 / 30.13 | element 5 |
| 9 | 3.8168 | 0.2557 | air |  |
| 10 | 8.0629 | 2.0573 | 1.89286 / 20.36 | element 6 |
| 11 | 66.7109 | 0.7931 | air |  |
| 12 | infinity | 0.4999 | air | stop |
| 13 | 16.2556 | 2.9857 | 1.804 / 46.53 | element 7 |
| 14 | -5.8824 | 0.9611 | air |  |
| 15 | -13.8293 | 1 | 1.85896 / 22.73 | element 8 |
| 16 | 6.7839 | 0.3092 | air |  |
| 17 | 9.9851 | 5.7409 | 1.497 / 81.54 | element 9 |
| 18 | -4.3747 | 0.7502 | 1.89286 / 20.36 | element 10 |
| 19 | -7.0771 | 0.2327 | air |  |
| 20 | 19.2912 | 2.5013 | 1.95906 / 17.47 | element 11 |
| 21 | -75.3266 | 1 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 4.4554 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 6.11 | mm | 0.0244 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
