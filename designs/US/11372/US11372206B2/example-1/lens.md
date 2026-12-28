# Camera lens, 15 elements, 84.92 mm, f/2.92

- lens: US11372206B2/example-1
- source: US11372206B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.92
- f_number: 2.92
- half_field_deg: 14.29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system with two lens groups of +−
refractive powers having five lens subgroups of +−+−− refractive powers, and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 84.92 mm
at f/2.92, with a half field of 14.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.769 | 4.95 | 1.59522 / 67.7 | element 1 |
| 2 | -78.387 | 0.2 | air |  |
| 3 | 42.021 | 3.75 | 1.6968 / 55.5 | element 2 |
| 4 | 261.454 | 1.33 | air |  |
| 5 | -96.584 | 1.2 | 1.92286 / 18.9 | element 3 |
| 6 | 415.073 | 1.6 | air |  |
| 7 | 261.175 | 1 | 1.69895 / 30.1 | element 4 |
| 8 | 37.911 | 0.26 | air |  |
| 9 | 41.132 | 3.54 | 1.83481 / 42.7 | element 5 |
| 10 | -1723.422 | 1.6 | air |  |
| 11 | -1684.155 | 1 | 2.001 / 29.1 | element 6 |
| 12 | 35.839 | 2.62 | air |  |
| 13 | -91.834 | 1 | 1.883 / 40.8 | element 7 |
| 14 | 30.951 | 3.81 | 1.95906 / 17.5 | element 8 |
| 15 | -3300.626 | 18.19 | air |  |
| 16 | infinity | 0.72 | air | stop |
| 17 | 110.584 | 4.65 | 1.7725 / 49.6 | element 9 |
| 18 | -50.295 | 0.2 | air |  |
| 19 | 55.762 | 7.23 | 1.603 / 65.4 | element 10 |
| 20 | -27.411 | 1.1 | 1.84666 / 23.8 | element 11 |
| 21 | -51.442 | 1.6 | air |  |
| 22 | -47.643 | 3.03 | 2.00069 / 25.5 | element 12 |
| 23 | -26.469 | 1.1 | 1.68414 / 46.5 | element 13 |
| 24 | 77.082 | 31.78 | air |  |
| 25 | -26.369 | 1.5 | 1.92119 / 24 | element 14 |
| 26 | -956.338 | 1.23 | air |  |
| 27 | 72.751 | 7.94 | 1.51633 / 64.1 | element 15 |
| 28 | -50.417 | 10.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.92 | mm | 0.34 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 10.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.29 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
