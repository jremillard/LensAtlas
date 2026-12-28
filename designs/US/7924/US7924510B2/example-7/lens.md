# Camera lens, 6 elements, 5.72 mm, f/2

- lens: US7924510B2/example-7
- source: US7924510B2
- example: Example 7, TABLE-US-00007 in text.md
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.3554 | 0.64931 | 1.7725 / 49.6 | element 1 |
| 2 | 5.719 | 1.70493 | air |  |
| 3 | 28.7135 | 3.89585 | 1.801 / 35 | element 2 |
| 4 | -11.6287 | 0.16985 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 7.7658 | 3.62302 | 1.755 / 52.3 | element 3 |
| 7 | -12.8605 | 1.33389 | air |  |
| 8 | -7.6813 | 0.66463 | 1.92286 / 18.9 | element 4 |
| 9 | 8.0697 | 0.75476 | air |  |
| 10 | -17.3973 | 1.98121 | 1.83481 / 42.7 | element 5 |
| 11 | -6.9902 | 0.10087 | air |  |
| 12 | 10.2018 | 2.42882 | 1.804 / 46.6 | element 6 |
| 13 | -24.0046 | 5.738022 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.74 | mm | 0.023 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.3 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
