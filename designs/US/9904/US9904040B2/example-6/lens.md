# Telephoto lens, 11 elements, 87.463 mm, f/2.06

- lens: US9904040B2/example-6
- source: US9904040B2
- example: Example 6, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.463
- f_number: 2.06
- half_field_deg: 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 87.463 mm at f/2.06, with a half
field of 9.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.54219 | 4.55 | 1.51633 / 64.14 | element 1 |
| 2 | -308.4824 | 0.52 | air |  |
| 3 | 57.11452 | 6.05 | 1.497 / 81.61 | element 2 |
| 4 | infinity | 0.18 | air |  |
| 5 | 54.95203 | 7.01 | 1.59522 / 67.73 | element 3 |
| 6 | -138.92 | 3 | 1.7495 / 35.33 | element 4 |
| 7 | 65.12954 | 6.029 | air |  |
| 8 | infinity | 0.2 | 1.53 / 56 |  |
| 9 | infinity | 1.821 | air |  |
| 10 | infinity | 4.6 | air | stop |
| 11 | -99.96703 | 2.61 | 1.92286 / 18.9 | element 5 |
| 12 | -53.995 | 1.49 | 1.63854 / 55.38 | element 6 |
| 13 | 38.38332 | 18.753 | air |  |
| 14 | -299.93361 | 2.8 | 1.59522 / 67.73 | element 7 |
| 15 | -65.51447 | 0.25 | air |  |
| 16 | 65.03027 | 6.51 | 1.83481 / 42.72 | element 8 |
| 17 | -43.003 | 1.35 | 1.6727 / 32.1 | element 9 |
| 18 | 33.7544 | 9.18 | air |  |
| 19 | 39.82254 | 6.4 | 1.713 / 53.87 | element 10 |
| 20 | -107.03524 | 5.75 | air |  |
| 21 | -75.1706 | 1.35 | 1.51742 / 52.43 | element 11 |
| 22 | 75.1706 | 20.784 | air |  |
| 23 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 24 | infinity | 2.117049 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.463 | mm | 0.35 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 24.77 | mm | 0.0991 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
