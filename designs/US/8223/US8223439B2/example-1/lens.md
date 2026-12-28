# Wide-angle lens, 11 elements, 15.5 mm, f/2.8

- lens: US8223439B2/example-1
- source: US8223439B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.5
- f_number: 2.8
- half_field_deg: 88.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the optical system". It has 11 elements with spherical surfaces only. The focal
length is 15.5 mm at f/2.8, with a half field of 88.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 88.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.5 | 2.7 | 1.804 / 46.6 | element 1 |
| 2 | 18.5 | 10.03 | air |  |
| 3 | 38.354 | 2.3 | 1.48749 / 70.2 | element 2 |
| 4 | 12.731 | 6.06 | air |  |
| 5 | -270.974 | 1.2 | 1.497 / 81.5 | element 3 |
| 6 | 24.738 | 4.68 | 1.8061 / 33.3 | element 4 |
| 7 | -39.277 | 0.5 | air |  |
| 8 | -42.382 | 2.72 | 1.53667 / 48.8 | element 5 |
| 9 | -14.485 | 3.03 | 1.8351 / 42 | element 6 |
| 10 | 72.84 | 6.97 | air |  |
| 11 | -58.118 | 0.33 | air | stop |
| 12 | 30.793 | 7.1 | 1.6357 / 35.6 | element 7 |
| 13 | -41.641 | 3.34 | air |  |
| 14 | -250.083 | 1.2 | 1.834 / 37.2 | element 8 |
| 15 | 26.924 | 4.37 | 1.497 / 81.5 | element 9 |
| 16 | -23.334 | 0.12 | air |  |
| 17 | 38.196 | 5.75 | 1.497 / 81.5 | element 10 |
| 18 | -15.351 | 2.1 | 1.8061 / 33.3 | element 11 |
| 19 | -39.005 | 42.107838 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.5 | mm | 0.062 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.12 | mm | 0.168 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 88.9 deg | 21.3 | mm | 0.426 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- The table does not mark the stop. Surface 11, a surface with air on both sides between the two
  lens units, is taken as the aperture stop SP.
- **Doubtful value** `ih` (no ray gets through): no chief ray traces at the printed 88.9 degrees; at
  87 degrees the traced height is already 21.29, against the printed 21.30.
