# Camera lens, 8 elements, 100 mm, f/4

- lens: US7312935B2/example-12
- source: US7312935B2
- example: Numerical Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus having
the same". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4, with a
half field of 29.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.563 | 4.18 | 1.885 / 41 | element 1 |
| 2 | 67.516 | 0.15 | air |  |
| 3 | 30.259 | 3.28 | 1.885 / 41 | element 2 |
| 4 | 33.221 | 1.5 | air |  |
| 5 | 61.286 | 1.8 | 1.85 / 23 | element 3 |
| 6 | 20.538 | 0.8 | 1.6959 / 17.7 | element 4 |
| 7 | 25.113 | 3.76 | air |  |
| 8 | 59.621 | 1.95 | 1.8745 / 33.4 | element 5 |
| 9 | 114.083 | 6.43 | air |  |
| 10 | infinity | 4.3 | air | stop |
| 11 | -91.143 | 3 | 1.885 / 41 | element 6 |
| 12 | -55.759 | 1.38 | air |  |
| 13 | -32.366 | 6.21 | 1.7578 / 28.9 | element 7 |
| 14 | -137.166 | 4.79 | 1.885 / 41 | element 8 |
| 15 | -39.141 | 76.572902 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
