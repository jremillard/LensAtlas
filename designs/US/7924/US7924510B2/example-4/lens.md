# Camera lens, 6 elements, 5.74 mm, f/1.5

- lens: US7924510B2/example-4
- source: US7924510B2
- example: Example 4, TABLE-US-00004 in text.md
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
| 1 | -32.004 | 0.6778 | 1.7725 / 49.6 | element 1 |
| 2 | 7.0336 | 3.71577 | air |  |
| 3 | 167.3698 | 1.73127 | 1.801 / 35 | element 2 |
| 4 | -14.7816 | 0.25329 | air |  |
| 5 | 6.6514 | 3.1188 | 1.755 / 52.3 | element 3 |
| 6 | -42.5582 | 1.56177 | air |  |
| 7 | infinity | 0.51367 | air | stop |
| 8 | -7.6177 | 0.60001 | 1.92286 / 18.9 | element 4 |
| 9 | 7.6177 | 0.51364 | air |  |
| 10 | infinity | 2.59001 | 1.83481 / 42.7 | element 5 |
| 11 | -7.374 | 0.1 | air |  |
| 12 | 8.1528 | 2.5803 | 1.755 / 52.3 | element 6 |
| 13 | -57.4927 | 5.222242 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.22 | mm | 0.0209 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.2 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
