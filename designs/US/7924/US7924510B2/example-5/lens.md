# Camera lens, 6 elements, 5.74 mm, f/1.5

- lens: US7924510B2/example-5
- source: US7924510B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.74
- f_number: 1.5
- half_field_deg: 27.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 6 elements with spherical surfaces only. The focal length is 5.74 mm
at f/1.5, with a half field of 27.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.3127 | 0.69239 | 1.7725 / 49.6 | element 1 |
| 2 | 7.6229 | 2.16278 | air |  |
| 3 | -153.37 | 1.99148 | 1.80518 / 25.4 | element 2 |
| 4 | -11.6022 | 2.47553 | air |  |
| 5 | 5.8999 | 3.84864 | 1.713 / 53.9 | element 3 |
| 6 | -19.3771 | 0.4761 | air |  |
| 7 | infinity | 0.53241 | air | stop |
| 8 | -7.3684 | 0.60097 | 1.92286 / 18.9 | element 4 |
| 9 | 7.0012 | 0.76968 | air |  |
| 10 | -47.7122 | 2.50915 | 1.83481 / 42.7 | element 5 |
| 11 | -6.9147 | 0.1 | air |  |
| 12 | 7.2536 | 2.50396 | 1.83481 / 42.7 | element 6 |
| 13 | 76.0766 | 4.69913 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 4.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.2 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
