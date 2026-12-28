# Camera lens, 10 elements, 1 mm, f/2.27

- lens: US9612426B2/example-5
- source: US9612426B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.27
- half_field_deg: 19.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 1 mm at f/2.27, with a half field of
19.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.732369 | 0.0439 | 1.62299 / 58.16 | element 1 |
| 2 | 1.251652 | 0.002 | air |  |
| 3 | 0.325418 | 0.1015 | 1.56384 / 60.67 | element 2 |
| 4 | 2.193252 | 0.0074 | air |  |
| 5 | 0.975494 | 0.0187 | 1.62004 / 36.26 | element 3 |
| 6 | 0.253837 | 0.0243 | air |  |
| 7 | 0.362121 | 0.0494 | 1.801 / 34.97 | element 4 |
| 8 | 1.342254 | 0.0108 | air |  |
| 9 | -38.769344 | 0.0159 | 1.5927 / 35.31 | element 5 |
| 10 | 0.326313 | 0.1143 | air |  |
| 11 | infinity | 0.1089 | air | stop |
| 12 | -0.230383 | 0.0254 | 1.51823 / 58.9 | element 6 |
| 13 | 1.038439 | 0.0821 | 1.497 / 81.61 | element 7 |
| 14 | -0.365134 | 0.002 | air |  |
| 15 | -70.417915 | 0.0796 | 1.6516 / 58.55 | element 8 |
| 16 | -0.498355 | 0.0198 | air |  |
| 17 | 20.274101 | 0.0423 | 1.83481 / 42.73 | element 9 |
| 18 | -1.139294 | 0.02 | 1.80518 / 25.42 | element 10 |
| 19 | -4.714885 | 0.6045 | air |  |
| 20 | infinity | 0.0076 | 1.5231 / 54.51 |  |
| 21 | infinity | 0.01 | 1.5374 / 61.72 |  |
| 22 | infinity | 0.000683 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
