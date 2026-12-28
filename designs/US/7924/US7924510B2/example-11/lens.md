# Camera lens, 6 elements, 5.72 mm, f/1.5

- lens: US7924510B2/example-11
- source: US7924510B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.72
- f_number: 1.5
- half_field_deg: 27.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 6 elements with spherical surfaces only. The focal length is 5.72 mm
at f/1.5, with a half field of 27.3 degrees.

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
| 1 | -45.5 | 0.68491 | 1.7725 / 49.6 | element 1 |
| 2 | 6.5206 | 3.40389 | air |  |
| 3 | -145.334 | 3.99782 | 1.801 / 35 | element 2 |
| 4 | -15.6675 | 0.23525 | air |  |
| 5 | 7.3609 | 3.84567 | 1.755 / 52.3 | element 3 |
| 6 | -31.7047 | 1.22809 | air |  |
| 7 | infinity | 0.69968 | air | stop |
| 8 | -8.4042 | 0.61207 | 1.9068 / 21.2 | element 4 |
| 9 | 8.4042 | 0.53848 | air |  |
| 10 | -100.111 | 1.84841 | 1.83481 / 42.7 | element 5 |
| 11 | -7.9919 | 0.1 | air |  |
| 12 | 9.2682 | 3.99955 | 1.755 / 52.3 | element 6 |
| 13 | -27.5287 | 5.600847 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.6 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.3 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
