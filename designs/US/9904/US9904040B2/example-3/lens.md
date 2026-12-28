# Telephoto lens, 11 elements, 90 mm, f/2.05

- lens: US9904040B2/example-3
- source: US9904040B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 90
- f_number: 2.05
- half_field_deg: 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 90 mm at f/2.05, with a half field
of 9.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.10816 | 4.3 | 1.53172 / 48.84 | element 1 |
| 2 | -216.95802 | 0.15 | air |  |
| 3 | 50.87975 | 6 | 1.497 / 81.61 | element 2 |
| 4 | infinity | 0.15 | air |  |
| 5 | 42.08665 | 6.71 | 1.618 / 63.33 | element 3 |
| 6 | -147.07879 | 3 | 1.7495 / 35.33 | element 4 |
| 7 | 41.93466 | 8.3 | air |  |
| 8 | infinity | 3.5 | air | stop |
| 9 | -94.61489 | 2.61 | 1.95906 / 17.47 | element 5 |
| 10 | -51.15155 | 1.5 | 1.65844 / 50.88 | element 6 |
| 11 | 37.19456 | 15.5 | air |  |
| 12 | 284.45806 | 2.6 | 1.497 / 81.54 | element 7 |
| 13 | -87.31973 | 0.1 | air |  |
| 14 | 115.45097 | 5.51 | 1.83481 / 42.72 | element 8 |
| 15 | -48.31101 | 1.35 | 1.6727 / 32.1 | element 9 |
| 16 | 40.98217 | 10 | air |  |
| 17 | 49.2122 | 5.75 | 1.713 / 53.87 | element 10 |
| 18 | -62.20075 | 7.5 | air |  |
| 19 | -51.68723 | 1.35 | 1.54814 / 45.78 | element 11 |
| 20 | 399.48375 | 23.401 | air |  |
| 21 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.011077 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 90 | mm | 0.36 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 27.281 | mm | 0.109 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
