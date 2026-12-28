# Wide-angle lens, 11 elements, 4.77 mm, f/2.8

- lens: US12607826B2/example-1
- source: US12607826B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 2.8
- half_field_deg: 105
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, lens apparatus, and
image pickup apparatus". It has 11 elements with spherical surfaces only. The focal length is 4.77
mm at f/2.8, with a half field of 105 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.343 | 1.75 | 2.001 / 29.1 | element 1 |
| 2 | 9.613 | 8.11 | air |  |
| 3 | 18.666 | 0.95 | 1.95375 / 32.3 | element 2 |
| 4 | 10.629 | 7.18 | air |  |
| 5 | -12.328 | 0.95 | 1.883 / 40.8 | element 3 |
| 6 | 41.971 | 1.81 | air |  |
| 7 | -92.352 | 3.5 | 2.00069 / 25.5 | element 4 |
| 8 | -15.446 | 1 | air |  |
| 9 | infinity | 13 | 1.883 / 40.8 |  |
| 10 | infinity | 3 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 23.042 | 0.7 | 1.90043 / 37.4 | element 5 |
| 13 | 12.054 | 3.8 | 1.54072 / 47.2 | element 6 |
| 14 | -17.283 | 0.25 | air |  |
| 15 | infinity | 12 | 1.883 / 40.8 |  |
| 16 | infinity | 3.1 | air |  |
| 17 | 10 | 3.59 | 1.43875 / 94.7 | element 7 |
| 18 | -12.548 | 0.2 | air |  |
| 19 | -13.486 | 0.85 | 1.83481 / 42.7 | element 8 |
| 20 | 10.509 | 4.12 | 1.497 / 81.5 | element 9 |
| 21 | -18.811 | 0.3 | air |  |
| 22 | 26.6 | 0.75 | 1.90043 / 37.4 | element 10 |
| 23 | 10.3 | 5.33 | 1.497 / 81.5 | element 11 |
| 24 | -24.585 | 13.51 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 13.51 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 8.75 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
