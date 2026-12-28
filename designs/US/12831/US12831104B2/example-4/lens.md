# Camera lens, 13 elements, 84.453 mm, f/1.24

- lens: US12831104B2/example-4
- source: US12831104B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.453
- f_number: 1.24
- half_field_deg: 14.31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 13 elements with spherical surfaces only. The focal length
is 84.453 mm at f/1.24, with a half field of 14.31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.311 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.2143 | 10.224 | 1.8929 / 20.36 | element 1 |
| 2 | 453.036 | 0.1 | air |  |
| 3 | 54.5976 | 9.054 | 1.5503 / 75.49 | element 2 |
| 4 | 258.6524 | 1 | 1.7283 / 28.46 | element 3 |
| 5 | 39.1638 | 1.66 | air |  |
| 6 | 45.1558 | 12.609 | 1.5928 / 68.62 | element 4 |
| 7 | -100.3906 | 1 | 1.9229 / 20.88 | element 5 |
| 8 | 119.0758 | 4 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 361.2899 | 1 | 1.553 / 55.07 | element 6 |
| 11 | 47.0735 | 21.625 | air |  |
| 12 | -36.425 | 1.3 | 1.6398 / 34.47 | element 7 |
| 13 | -49.6895 | 0.1 | air |  |
| 14 | -131.6092 | 5.891 | 1.7292 / 54.67 | element 8 |
| 15 | -54.7849 | 0.1 | air |  |
| 16 | 50.6772 | 14.609 | 1.7725 / 49.6 | element 9 |
| 17 | -230.5704 | 2 | air |  |
| 18 | 113.4024 | 1 | 1.8081 / 22.74 | element 10 |
| 19 | 52.3424 | 9.109 | air |  |
| 20 | 89.2568 | 1 | 1.9229 / 20.88 | element 11 |
| 21 | 36.4463 | 0.1 | air |  |
| 22 | 36.3836 | 9.726 | 1.9591 / 17.47 | element 12 |
| 23 | 183.6004 | 8.074 | air |  |
| 24 | -38.1283 | 1 | 1.7408 / 27.79 | element 13 |
| 25 | -98.0949 | 9.13 | air |  |
| 26 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 27 | infinity | 1.009333 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.453 | mm | 0.338 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
