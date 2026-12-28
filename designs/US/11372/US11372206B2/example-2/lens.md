# Camera lens, 14 elements, 94.82 mm, f/2.92

- lens: US11372206B2/example-2
- source: US11372206B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 94.82
- f_number: 2.92
- half_field_deg: 12.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system with two lens groups of +−
refractive powers having five lens subgroups of +−+−− refractive powers, and image pickup apparatus
including the same". It has 14 elements with spherical surfaces only. The focal length is 94.82 mm
at f/2.92, with a half field of 12.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.877 | 4.52 | 1.7725 / 49.6 | element 1 |
| 2 | -109.752 | 0.2 | air |  |
| 3 | 49.078 | 3.96 | 1.6968 / 55.5 | element 2 |
| 4 | 549.22 | 1.14 | air |  |
| 5 | -138.305 | 1.2 | 1.84666 / 23.8 | element 3 |
| 6 | 73.379 | 0.2 | air |  |
| 7 | 42.661 | 3.75 | 1.59522 / 67.7 | element 4 |
| 8 | 112.382 | 1.65 | air |  |
| 9 | 106.128 | 1.1 | 1.801 / 35 | element 5 |
| 10 | 36.169 | 2.95 | air |  |
| 11 | -141.363 | 1.1 | 1.883 / 40.8 | element 6 |
| 12 | 30.61 | 3.45 | 1.95906 / 17.5 | element 7 |
| 13 | 103.569 | 21.57 | air |  |
| 14 | infinity | 0.94 | air | stop |
| 15 | 140.927 | 4.17 | 1.6968 / 55.5 | element 8 |
| 16 | -53.458 | 0.2 | air |  |
| 17 | 53.875 | 6.89 | 1.59522 / 67.7 | element 9 |
| 18 | -28.821 | 1.1 | 1.84666 / 23.8 | element 10 |
| 19 | -63.777 | 1.6 | air |  |
| 20 | -66.701 | 3.42 | 1.84666 / 23.8 | element 11 |
| 21 | -24.953 | 1.1 | 1.673 / 38.1 | element 12 |
| 22 | 53.309 | 35.72 | air |  |
| 23 | -30.14 | 1.5 | 1.48749 / 70.2 | element 13 |
| 24 | -671.724 | 0.2 | air |  |
| 25 | 93.67 | 4.77 | 1.51432 / 64.7 | element 14 |
| 26 | -130.451 | 14.11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94.82 | mm | 0.379 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.11 | mm | 0.0564 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.85 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
