# Wide-angle lens, 11 elements, 5.52 mm, f/2.8

- lens: US12607826B2/example-5
- source: US12607826B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, and
image pickup apparatus". It has 11 elements with spherical surfaces only. The focal length is 5.52
mm at f/2.8, with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.206 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 9.259 | 5 | air |  |
| 3 | 12.311 | 0.95 | 2.001 / 29.1 | element 2 |
| 4 | 9.324 | 6.64 | air |  |
| 5 | -14.733 | 0.95 | 1.95375 / 32.3 | element 3 |
| 6 | 33.722 | 1.95 | air |  |
| 7 | 137.773 | 3.88 | 1.8081 / 22.8 | element 4 |
| 8 | -15.142 | 1 | air |  |
| 9 | infinity | 13 | 1.804 / 46.6 |  |
| 10 | infinity | 4.75 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 41.415 | 0.7 | 1.90043 / 37.4 | element 5 |
| 13 | 13.82 | 3.8 | 1.54072 / 47.2 | element 6 |
| 14 | -16.28 | 1 | air |  |
| 15 | infinity | 12 | 1.804 / 46.6 |  |
| 16 | infinity | 1.5 | air |  |
| 17 | 14.453 | 3.9 | 1.43875 / 94.7 | element 7 |
| 18 | -15.731 | 0.2 | air |  |
| 19 | -16.263 | 0.85 | 1.83481 / 42.7 | element 8 |
| 20 | 49.982 | 3.7 | 1.497 / 81.5 | element 9 |
| 21 | -18.284 | 1.36 | air |  |
| 22 | 23.655 | 0.75 | 1.90043 / 37.4 | element 10 |
| 23 | 9.552 | 6.35 | 1.497 / 81.5 | element 11 |
| 24 | -42.522 | 14.83 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.83 | mm | 0.0593 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 8.75 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
