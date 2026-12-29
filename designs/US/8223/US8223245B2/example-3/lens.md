# Camera lens, 6 elements, 16.36 mm

- lens: US8223245B2/example-3
- source: US8223245B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.36
- f_number: 1.6
- half_field_deg: 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and image pickup apparatus". It
has 6 elements with spherical surfaces only. The focal length is 16.36 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.655 | 2.2 | 1.58144 / 40.7 | element 1 |
| 2 | 14.502 | 2.5 | air |  |
| 3 | 13.909 | 4.49 | 1.788 / 47.4 | element 2 |
| 4 | -829.954 | 0.2 | air |  |
| 5 | 9.587 | 4.5 | 1.883 / 40.8 | element 3 |
| 6 | 21.846 | 0.8 | air |  |
| 7 | -1893.4 | 1.5 | 1.92286 / 18.9 | element 4 |
| 8 | 5.819 | 0.87 | air |  |
| 9 | infinity | 0.2 | air | stop |
| 10 | 7.524 | 1.78 | 1.92286 / 18.9 | element 5 |
| 11 | 6.524 | 2 | air |  |
| 12 | 10.717 | 2.48 | 1.883 / 40.8 | element 6 |
| 13 | -21.255 | 5.693964 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.36 | mm | 0.0654 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
