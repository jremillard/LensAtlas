# Wide-angle lens, 11 elements, 15.5 mm, f/2.8

- lens: US8223439B2/example-2
- source: US8223439B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.5
- f_number: 2.8
- half_field_deg: 87
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the optical system". It has 11 elements with spherical surfaces only. The focal
length is 15.5 mm at f/2.8, with a half field of 87 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 87.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.5 | 2.7 | 1.83481 / 42.7 | element 1 |
| 2 | 18.8 | 10.03 | air |  |
| 3 | 83.55 | 2.3 | 1.48749 / 70.2 | element 2 |
| 4 | 12.582 | 5.08 | air |  |
| 5 | 527.335 | 1.2 | 1.43875 / 95 | element 3 |
| 6 | 26.822 | 4.49 | 1.8061 / 33.3 | element 4 |
| 7 | -35.181 | 0.5 | air |  |
| 8 | -36.979 | 2.47 | 1.56219 / 44.5 | element 5 |
| 9 | -15.301 | 3.36 | 1.83495 / 42.7 | element 6 |
| 10 | 76.94 | 6.97 | air |  |
| 11 | -58.118 | 0.33 | air | stop |
| 12 | 30.748 | 7.12 | 1.62401 / 41.5 | element 7 |
| 13 | -40.99 | 4.37 | air |  |
| 14 | 324.265 | 1.2 | 1.834 / 37.2 | element 8 |
| 15 | 26.924 | 4.11 | 1.497 / 81.5 | element 9 |
| 16 | -25.385 | 0.11 | air |  |
| 17 | 43.156 | 5.75 | 1.43875 / 95 | element 10 |
| 18 | -14.973 | 2.4 | 1.8061 / 33.3 | element 11 |
| 19 | -33.655 | 40.773252 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.5 | mm | 0.062 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 40.78 | mm | 0.163 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 87.0 deg | 21.3 | mm | 0.426 | printed | TABLE-US-00002 or the text next to it |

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
