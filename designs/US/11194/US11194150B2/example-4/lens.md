# Wide-angle lens, 5 elements, 0.637 mm, f/4.89

- lens: US11194150B2/example-4
- source: US11194150B2
- example: Example 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.637
- f_number: 4.89
- half_field_deg: 67.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Objective lens for an endoscope and
endoscope". It has 5 elements with spherical surfaces only. The focal length is 0.637 mm at f/4.89,
with a half field of 67.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3961 | 1.88299 / 40.78 | element 1 |
| 2 | 0.5 | 0.4226 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | infinity | 0.8068 | 1.59551 / 39.24 | element 2 |
| 5 | -0.778 | 0.1 | air |  |
| 6 | 35.216 | 0.4413 | 1.497 / 81.54 | element 3 |
| 7 | -1.382 | 0.1 | air |  |
| 8 | 1.995 | 0.6581 | 1.53775 / 74.7 | element 4 |
| 9 | -0.953 | 0.25 | 1.95906 / 17.47 | element 5 |
| 10 | -3.235 | 0.4046 | air |  |
| 11 | infinity | 0.7 | 2.001 / 29.13 |  |
| 12 | infinity | 0.35 | 1.51633 / 64.06 |  |
| 13 | infinity | -0.048422 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.637 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.937 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
