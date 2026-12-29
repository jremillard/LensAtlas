# Camera lens, 6 elements, 16.19 mm

- lens: US8223245B2/example-5
- source: US8223245B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.19
- f_number: 1.6
- half_field_deg: 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and image pickup apparatus". It
has 6 elements with spherical surfaces only. The focal length is 16.19 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.103 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 10.512 | 0.92 | air |  |
| 3 | 11.906 | 4.09 | 1.883 / 40.3 | element 2 |
| 4 | 2744.38 | 0.2 | air |  |
| 5 | 7.726 | 2.74 | 1.883 / 40.8 | element 3 |
| 6 | 12.582 | 0.8 | air |  |
| 7 | 18.419 | 0.8 | 1.92286 / 18.9 | element 4 |
| 8 | 5.599 | 1 | air |  |
| 9 | infinity | 1.35 | air | stop |
| 10 | 38.529 | 0.75 | 1.51742 / 52.4 | element 5 |
| 11 | 6.605 | 1 | air |  |
| 12 | 9.144 | 2.96 | 1.816 / 46.6 | element 6 |
| 13 | -18.269 | 5.888361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.19 | mm | 0.0648 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.88 | mm | 0.0235 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
