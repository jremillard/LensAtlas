# Wide-angle lens, 5 elements, 0.48 mm, f/2.98

- lens: US10101575B2/example-8
- source: US10101575B2
- example: Example 8, TABLE-US-00008 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.48
- f_number: 2.98
- half_field_deg: 66.11
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It
has 5 elements with spherical surfaces only. The focal length is 0.48 mm at f/2.98, with a half
field of 66.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.11 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 0.427 | 0.52 | air |  |
| 3 | 2.314 | 0.3 | 1.883 / 40.76 | element 2 |
| 4 | 0.65 | 0.6 | 1.62004 / 36.26 | element 3 |
| 5 | -0.738 | 0.02 | air |  |
| 6 | infinity | 0.01 | air | stop |
| 7 | infinity | 0.55 | air |  |
| 8 | 1.578 | 0.6 | 1.72916 / 54.68 | element 4 |
| 9 | -0.8 | 0.2 | 1.95906 / 17.47 | element 5 |
| 10 | -2.029 | 0.38 | air |  |
| 11 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 12 | infinity | 0 | 1.513 / 64.01 |  |
| 13 | infinity | 0.5 | 1.5051 / 63.26 |  |
| 14 | infinity | -0.011515 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.48 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
