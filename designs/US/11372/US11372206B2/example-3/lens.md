# Camera lens, 14 elements, 96.96 mm, f/2.92

- lens: US11372206B2/example-3
- source: US11372206B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 96.96
- f_number: 2.92
- half_field_deg: 12.58
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system with two lens groups of +−
refractive powers having five lens subgroups of +−+−− refractive powers, and image pickup apparatus
including the same". It has 14 elements with spherical surfaces only. The focal length is 96.96 mm
at f/2.92, with a half field of 12.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.508 | 4.37 | 1.755 / 52.3 | element 1 |
| 2 | -93.628 | 0.2 | air |  |
| 3 | 46.19 | 4.55 | 1.618 / 63.4 | element 2 |
| 4 | -3054.076 | 1.15 | air |  |
| 5 | -108.797 | 2 | 1.84666 / 23.8 | element 3 |
| 6 | 98.57 | 0.19 | air |  |
| 7 | 41.581 | 3.1 | 1.59522 / 67.7 | element 4 |
| 8 | 109.862 | 1.93 | air |  |
| 9 | 181.348 | 1.5 | 2.001 / 29.1 | element 5 |
| 10 | 37.857 | 2.58 | air |  |
| 11 | -389.867 | 1.5 | 1.8919 / 37.1 | element 6 |
| 12 | 27.6 | 4.38 | 1.95906 / 17.5 | element 7 |
| 13 | 159.635 | 20.87 | air |  |
| 14 | infinity | 1.07 | air | stop |
| 15 | 179.704 | 3.78 | 1.804 / 46.5 | element 8 |
| 16 | -57.235 | 0.19 | air |  |
| 17 | 53.636 | 6.32 | 1.755 / 52.3 | element 9 |
| 18 | -31.881 | 1.5 | 1.89286 / 20.4 | element 10 |
| 19 | -120.842 | 1.64 | air |  |
| 20 | -97.161 | 2.97 | 1.92286 / 18.9 | element 11 |
| 21 | -30.599 | 0.99 | 1.72047 / 34.7 | element 12 |
| 22 | 39.794 | 29.87 | air |  |
| 23 | -24.877 | 1.99 | 1.755 / 52.3 | element 13 |
| 24 | 504.684 | 0.19 | air |  |
| 25 | 73.407 | 9.13 | 1.48749 / 70.2 | element 14 |
| 26 | -38.742 | 10.61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 96.96 | mm | 0.388 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 10.61 | mm | 0.0485 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.58 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.1109): the printed height is that without distortion.
