# Camera lens, 6 elements, 5.75 mm, f/1.5

- lens: US7924510B2/example-3
- source: US7924510B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.75
- f_number: 1.5
- half_field_deg: 27.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus equipped
with the imaging lens". It has 6 elements with spherical surfaces only. The focal length is 5.75 mm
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
| 1 | -17.1056 | 0.67781 | 1.84016 / 42.7 | element 1 |
| 2 | 7.1362 | 2.60612 | air |  |
| 3 | 16.1261 | 3.60477 | 1.83285 / 44.6 | element 2 |
| 4 | -10.4906 | 0.10641 | air |  |
| 5 | 7.0738 | 2.01853 | 1.72679 / 55.1 | element 3 |
| 6 | 17.156 | 2.05918 | air |  |
| 7 | infinity | 0.43205 | air | stop |
| 8 | -8.9674 | 0.6 | 1.92286 / 18.9 | element 4 |
| 9 | 8.9674 | 0.44244 | air |  |
| 10 | -361.47 | 2.50568 | 1.84851 / 43.1 | element 5 |
| 11 | -7.5521 | 0.1 | air |  |
| 12 | 8.8441 | 2.55015 | 1.74074 / 5.39 | element 6 |
| 13 | -36.6385 | 5.236412 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.75 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 5.24 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 27.2 deg | 2.675 | mm | 0.0535 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- The patent prints an Abbe number of 5.39 for the glass of index 1.74074 (surface 12). This is
  impossible and looks like a printing error; colour calculations with it are not meaningful.
