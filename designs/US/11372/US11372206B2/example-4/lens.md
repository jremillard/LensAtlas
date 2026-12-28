# Camera lens, 15 elements, 99.3 mm, f/2.92

- lens: US11372206B2/example-4
- source: US11372206B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.3
- f_number: 2.92
- half_field_deg: 12.29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system with two lens groups of +−
refractive powers having five lens subgroups of +−+−− refractive powers, and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 99.3 mm at
f/2.92, with a half field of 12.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.686 | 4.4 | 1.804 / 46.5 | element 1 |
| 2 | -161.368 | 0.2 | air |  |
| 3 | 45.012 | 4.12 | 1.755 / 52.3 | element 2 |
| 4 | 121.651 | 2.04 | air |  |
| 5 | -201.515 | 1.2 | 1.89286 / 20.4 | element 3 |
| 6 | 102.603 | 1.41 | air |  |
| 7 | 84.89 | 0.97 | 2.001 / 29.1 | element 4 |
| 8 | 28.65 | 0.52 | air |  |
| 9 | 29.222 | 6.49 | 1.83481 / 42.7 | element 5 |
| 10 | -238.917 | 1.54 | air |  |
| 11 | 227.73 | 1 | 1.95375 / 32.3 | element 6 |
| 12 | 34.625 | 3.66 | air |  |
| 13 | -85.745 | 1 | 1.72 / 46 | element 7 |
| 14 | 33.107 | 4.37 | 1.95906 / 17.5 | element 8 |
| 15 | 1872.863 | 30.14 | air |  |
| 16 | infinity | 0.68 | air | stop |
| 17 | 120.208 | 4.94 | 1.59522 / 67.7 | element 9 |
| 18 | -50.412 | 2.74 | air |  |
| 19 | 54.708 | 6.46 | 1.48749 / 70.2 | element 10 |
| 20 | -34.258 | 1.1 | 1.84666 / 23.8 | element 11 |
| 21 | -68.301 | 1.94 | air |  |
| 22 | -48.064 | 1.1 | 1.83481 / 42.7 | element 12 |
| 23 | 58.225 | 12.73 | air |  |
| 24 | 183.255 | 6.51 | 1.60342 / 38 | element 13 |
| 25 | -36.485 | 43.62 | air |  |
| 26 | -63.376 | 1.5 | 1.95906 / 17.5 | element 14 |
| 27 | -524.534 | 0.54 | air |  |
| 28 | -181.278 | 2 | 2.001 / 29.1 | element 15 |
| 29 | -1831.006 | 11.1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.3 | mm | 0.397 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 11.1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.29 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
