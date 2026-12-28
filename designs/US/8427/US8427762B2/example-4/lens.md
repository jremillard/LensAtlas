# Telephoto lens, 10 elements, 133.3 mm, f/2.06

- lens: US8427762B2/example-4
- source: US8427762B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 133.3
- f_number: 2.06
- half_field_deg: 9.22
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the optical system". It has 10 elements with spherical surfaces only. The focal length is
133.3 mm at f/2.06, with a half field of 9.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.402 | 10.56 | 1.59282 / 68.6 | element 1 |
| 2 | -1157.708 | 0.15 | air |  |
| 3 | 69.524 | 5.89 | 1.84666 / 23.9 | element 2 |
| 4 | 181.327 | 1.78 | air |  |
| 5 | 558.435 | 3.5 | 1.8 / 29.8 | element 3 |
| 6 | 32.649 | 13.67 | 1.55332 / 71.7 | element 4 |
| 7 | 310.611 | 0.15 | air |  |
| 8 | 25.606 | 3.5 | 1.51633 / 64.1 | element 5 |
| 9 | 23.843 | 11.87 | air |  |
| 10 | infinity | 3.26 | air | stop |
| 11 | -387.775 | 7.83 | 1.84666 / 23.9 | element 6 |
| 12 | -37.589 | 2 | 1.79952 / 42.2 | element 7 |
| 13 | 45.068 | 21.84 | air |  |
| 14 | -55.751 | 2 | 1.7552 / 27.5 | element 8 |
| 15 | 73.482 | 9.26 | 1.804 / 46.6 | element 9 |
| 16 | -55.518 | 1.57 | air |  |
| 17 | 83.836 | 8.21 | 1.883 / 40.8 | element 10 |
| 18 | -1879.098 | 51.86 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 133.3 | mm | 0.533 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 51.86 | mm | 0.207 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.22 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
