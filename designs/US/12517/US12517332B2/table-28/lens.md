# Wide-angle lens, 12 elements, 5.28 mm, f/2.8

- lens: US12517332B2/table-28
- source: US12517332B2
- example: Table 28, TABLE-US-00028 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.28
- f_number: 2.8
- half_field_deg: 92.78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image pickup
apparatus having the same". It has 12 elements with spherical surfaces only. The focal length is
5.28 mm at f/2.8, with a half field of 92.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 92.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.517 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 8.89 | 5 | air |  |
| 3 | 13.302 | 0.95 | 1.95375 / 32.3 | element 2 |
| 4 | 9.773 | 5.55 | air |  |
| 5 | -12.578 | 0.95 | 1.854 / 40.4 | element 3 |
| 6 | 42.227 | 1.71 | air |  |
| 7 | -768.01 | 3.59 | 2.001 / 29.1 | element 4 |
| 8 | -14.928 | 1 | air |  |
| 9 | infinity | 13 | 1.51633 / 64.1 |  |
| 10 | infinity | 1.5 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 38.023 | 0.7 | 1.83481 / 42.7 | element 5 |
| 13 | 10.689 | 3.8 | 1.54072 / 47.2 | element 6 |
| 14 | -13.743 | 3.25 | air |  |
| 15 | -17.693 | 3 | 1.51633 / 64.1 | element 7 |
| 16 | -26.895 | 1.53 | air |  |
| 17 | 33.783 | 3.63 | 1.497 / 81.5 | element 8 |
| 18 | -11.38 | 0.85 | 1.804 / 46.6 | element 9 |
| 19 | -32.6 | 0 | air |  |
| 20 | 39.031 | 5.77 | 1.497 / 81.5 | element 10 |
| 21 | -17.536 | 0.3 | air |  |
| 22 | 43.756 | 0.75 | 1.95375 / 32.3 | element 11 |
| 23 | 9.595 | 7 | 1.497 / 81.5 | element 12 |
| 24 | -29.11 | 13.51 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.28 | mm | 0.0211 | printed | TABLE-US-00028 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.51 | mm | 0.054 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Image height 8.55 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
