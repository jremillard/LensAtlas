# Camera lens, 6 elements, 5.72 mm, f/2

- lens: US7924510B2/example-12
- source: US7924510B2
- example: Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.72
- f_number: 2
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 6 elements with spherical surfaces only. The focal length is 5.72 mm
at f/2, with a half field of 27.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.5 | 0.64934 | 1.5168 / 64.2 | element 1 |
| 2 | 5.315 | 2.1325 | air |  |
| 3 | -15.3375 | 3.99934 | 1.80518 / 25.4 | element 2 |
| 4 | -11.5509 | 3.9993 | air |  |
| 5 | 7.744 | 3.63714 | 1.713 / 53.9 | element 3 |
| 6 | -12.7625 | 0.1 | air |  |
| 7 | infinity | 0.70057 | air | stop |
| 8 | -8.3902 | 2.39743 | 1.80518 / 25.4 | element 4 |
| 9 | 8.3902 | 0.52737 | air |  |
| 10 | -142.207 | 1.65159 | 1.713 / 53.9 | element 5 |
| 11 | -8.9239 | 0.10022 | air |  |
| 12 | 9.1305 | 3.99965 | 1.713 / 53.9 | element 6 |
| 13 | -46.9713 | 6.459337 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 6.46 | mm | 0.0258 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.3 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
