# Camera lens, 6 elements, 5.72 mm, f/2

- lens: US7924510B2/example-9
- source: US7924510B2
- example: Example 9, TABLE-US-00009 in text.md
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
| 1 | -15.8322 | 0.68 | 1.835 / 42.7 | element 1 |
| 2 | 7.3822 | 3.25 | air |  |
| 3 | 125.1573 | 2.09 | 1.835 / 42.7 | element 2 |
| 4 | -10.5395 | 0.17 | air |  |
| 5 | 6.5127 | 3.51 | 1.773 / 49.6 | element 3 |
| 6 | -41.8796 | 1.03 | air |  |
| 7 | infinity | 0.72 | air | stop |
| 8 | -8.0951 | 0.6 | 2.144 / 17.8 | element 4 |
| 9 | 8.0951 | 0.57 | air |  |
| 10 | -78.036 | 2.5 | 1.834 / 37.2 | element 5 |
| 11 | -6.7242 | 0.1 | air |  |
| 12 | 9.1594 | 2.44 | 1.755 / 52.3 | element 6 |
| 13 | -33.119 | 5.177122 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.18 | mm | 0.0207 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.3 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
