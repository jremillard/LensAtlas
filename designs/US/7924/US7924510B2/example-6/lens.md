# Camera lens, 6 elements, 5.74 mm, f/1.5

- lens: US7924510B2/example-6
- source: US7924510B2
- example: Example 6, TABLE-US-00006 in text.md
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
| 1 | -24.0957 | 0.69235 | 1.7725 / 49.6 | element 1 |
| 2 | 6.5987 | 1.30689 | air |  |
| 3 | -87.8023 | 3.25557 | 1.80518 / 25.4 | element 2 |
| 4 | -11.278 | 1.07704 | air |  |
| 5 | 7.1058 | 3.35569 | 1.7725 / 49.6 | element 3 |
| 6 | -16.9837 | 0.1003 | air |  |
| 7 | infinity | 1.14662 | air | stop |
| 8 | -8.0805 | 0.61933 | 1.92286 / 18.9 | element 4 |
| 9 | 8.7376 | 0.92867 | air |  |
| 10 | -84.6382 | 2.38619 | 1.83481 / 42.7 | element 5 |
| 11 | -7.6128 | 0.10001 | air |  |
| 12 | 10.9176 | 2.16756 | 1.83481 / 42.7 | element 6 |
| 13 | -50.7634 | 6.226458 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 6.23 | mm | 0.0249 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.2 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
