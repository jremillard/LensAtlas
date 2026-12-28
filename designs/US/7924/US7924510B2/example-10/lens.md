# Camera lens, 6 elements, 5.72 mm, f/2

- lens: US7924510B2/example-10
- source: US7924510B2
- example: Example 10, TABLE-US-00010 in text.md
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
| 1 | -74.1533 | 0.63201 | 1.7725 / 49.6 | element 1 |
| 2 | 5.7227 | 4.11305 | air |  |
| 3 | 75.6884 | 1.93859 | 1.801 / 35 | element 2 |
| 4 | -21.081 | 0.17031 | air |  |
| 5 | 6.6432 | 3.6348 | 1.755 / 52.3 | element 3 |
| 6 | -33.5285 | 1.06284 | air |  |
| 7 | infinity | 0.74112 | air | stop |
| 8 | -7.7989 | 0.6102 | 2.0017 / 20.6 | element 4 |
| 9 | 7.7989 | 0.57785 | air |  |
| 10 | 31.2759 | 1.40512 | 1.83481 / 42.7 | element 5 |
| 11 | -6.8593 | 0.1 | air |  |
| 12 | 7.8183 | 2.95932 | 1.755 / 52.3 | element 6 |
| 13 | 53.1785 | 5.617172 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.62 | mm | 0.0225 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.3 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
