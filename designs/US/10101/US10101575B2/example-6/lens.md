# Wide-angle lens, 6 elements, 0.44 mm, f/2.99

- lens: US10101575B2/example-6
- source: US10101575B2
- example: Example 6, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.44
- f_number: 2.99
- half_field_deg: 81.28
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It
has 6 elements with spherical surfaces only. The focal length is 0.44 mm at f/2.99, with a half
field of 81.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81.275 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 1.883 / 40.76 | element 1 |
| 2 | 0.442 | 0.42 | air |  |
| 3 | -5.14 | 0.7 | 1.69895 / 30.13 | element 2 |
| 4 | -0.9 | 0.05 | air |  |
| 5 | infinity | 0.31 | 1.514 / 85.67 |  |
| 6 | infinity | 0.05 | air |  |
| 7 | infinity | 0.05 | air | stop |
| 8 | infinity | 0.25 | 1.883 / 40.76 | element 3 |
| 9 | 1.578 | 0.67 | 1.51633 / 64.14 | element 4 |
| 10 | -1.264 | 0.03 | air |  |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 0.03 | air |  |
| 13 | 1.572 | 0.78 | 1.72916 / 54.68 | element 5 |
| 14 | -0.925 | 0.25 | 1.95906 / 17.47 | element 6 |
| 15 | -2.261 | 0.36 | air |  |
| 16 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.52 | 1.5051 / 63.26 |  |
| 18 | infinity | -0.013186 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.44 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
