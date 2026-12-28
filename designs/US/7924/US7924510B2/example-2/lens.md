# Camera lens, 6 elements, 5.74 mm, f/1.5

- lens: US7924510B2/example-2
- source: US7924510B2
- example: Example 2, TABLE-US-00002 in text.md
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
| 1 | -19.7663 | 0.67776 | 1.7725 / 49.6 | element 1 |
| 2 | 6.9932 | 2.76106 | air |  |
| 3 | infinity | 1.87921 | 1.801 / 35 | element 2 |
| 4 | -11.5477 | 0.1009 | air |  |
| 5 | 6.6151 | 3.31055 | 1.755 / 52.3 | element 3 |
| 6 | -25.7487 | 1.1598 | air |  |
| 7 | infinity | 0.50965 | air | stop |
| 8 | -7.6738 | 0.60014 | 1.92286 / 18.9 | element 4 |
| 9 | 7.6738 | 0.58827 | air |  |
| 10 | -48.1189 | 2.4393 | 1.83481 / 42.7 | element 5 |
| 11 | -7.1134 | 0.1 | air |  |
| 12 | 9.1161 | 2.60791 | 1.755 / 52.3 | element 6 |
| 13 | -27.3505 | 5.360903 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.36 | mm | 0.0214 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.2 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
