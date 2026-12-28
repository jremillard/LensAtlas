# Telephoto lens, 12 elements, 87.321 mm, f/2.06

- lens: US9904040B2/example-4
- source: US9904040B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.321
- f_number: 2.06
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 87.321 mm at f/2.06, with a half
field of 9.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.20817 | 6 | 1.56384 / 60.67 | element 1 |
| 2 | -380.00065 | 0.15 | air |  |
| 3 | 70 | 5.5 | 1.497 / 81.61 | element 2 |
| 4 | 5887.83753 | 0.15 | air |  |
| 5 | 47.82264 | 6.76 | 1.618 / 63.33 | element 3 |
| 6 | -144.23297 | 1.59 | 1.72047 / 34.71 | element 4 |
| 7 | 54.56241 | 9.705 | air |  |
| 8 | infinity | 4.794 | air | stop |
| 9 | -157.76582 | 1.51 | 1.63854 / 55.38 | element 5 |
| 10 | 28.56138 | 2.85 | 1.92286 / 18.9 | element 6 |
| 11 | 34.57598 | 18.38 | air |  |
| 12 | 97.87959 | 4 | 1.603 / 65.44 | element 7 |
| 13 | -61.34955 | 0.1 | air |  |
| 14 | 411.38749 | 6.01 | 1.804 / 46.58 | element 8 |
| 15 | -95.45173 | 1.35 | 1.6727 / 32.1 | element 9 |
| 16 | 36.32093 | 7.5 | air |  |
| 17 | 45.67941 | 7.86 | 1.883 / 40.76 | element 10 |
| 18 | -35.68214 | 2 | 1.68893 / 31.07 | element 11 |
| 19 | -384.43582 | 3.662 | air |  |
| 20 | -57.41352 | 1.35 | 1.51633 / 64.14 | element 12 |
| 21 | 268.42823 | 20.816 | air |  |
| 22 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 23 | infinity | 2.009592 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.321 | mm | 0.349 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 24.697 | mm | 0.0988 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
