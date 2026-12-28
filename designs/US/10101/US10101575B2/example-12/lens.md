# Wide-angle lens, 6 elements, 0.45 mm, f/2.98

- lens: US10101575B2/example-12
- source: US10101575B2
- example: Example 12, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.45
- f_number: 2.98
- half_field_deg: 79.83
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It
has 6 elements with spherical surfaces only. The focal length is 0.45 mm at f/2.98, with a half
field of 79.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.83 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.883 / 40.76 | element 1 |
| 2 | 0.558 | 0.8 | air |  |
| 3 | -21.491 | 0.4 | 1.95906 / 17.47 | element 2 |
| 4 | -2.925 | 0.05 | air |  |
| 5 | infinity | 0.25 | air | stop |
| 6 | 4.374 | 0.2 | 1.883 / 40.76 | element 3 |
| 7 | 1.019 | 0.7 | 1.6968 / 55.53 | element 4 |
| 8 | -1.346 | 0.03 | air |  |
| 9 | 1.331 | 0.9 | 1.72916 / 54.68 | element 5 |
| 10 | -0.98 | 0.28 | 1.95906 / 17.47 | element 6 |
| 11 | -36.237 | 0.21 | air |  |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.42 | 1.5051 / 63.26 |  |
| 14 | infinity | -0.016539 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.45 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
