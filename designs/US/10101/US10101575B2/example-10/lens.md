# Wide-angle lens, 6 elements, 0.44 mm, f/2.98

- lens: US10101575B2/example-10
- source: US10101575B2
- example: Example 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.44
- f_number: 2.98
- half_field_deg: 80.89
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It
has 6 elements with spherical surfaces only. The focal length is 0.44 mm at f/2.98, with a half
field of 80.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.89 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.883 / 40.76 | element 1 |
| 2 | 0.561 | 0.37 | air |  |
| 3 | infinity | 0.31 | 1.514 / 85.67 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 0.72 | 1.95906 / 17.47 | element 2 |
| 6 | -2.598 | 0.05 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | infinity | 0.2 | 1.883 / 40.76 | element 3 |
| 9 | 1.02 | 0.7 | 1.6968 / 55.53 | element 4 |
| 10 | -1.169 | 0.03 | air |  |
| 11 | 1.29 | 0.9 | 1.72916 / 54.68 | element 5 |
| 12 | -0.949 | 0.28 | 1.95906 / 17.47 | element 6 |
| 13 | -7.77 | 0.21 | air |  |
| 14 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.42 | 1.5051 / 63.26 |  |
| 16 | infinity | -0.015768 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.44 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
