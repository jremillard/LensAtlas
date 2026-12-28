# Telephoto lens, 19 elements, 494.99 mm, f/5.79

- lens: US12742949B2/example-4
- source: US12742949B2
- example: Numerical Example 4, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 494.99
- f_number: 5.79
- half_field_deg: 2.48
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by SIGMA CORPORATION from the patent "Imaging optical system". It has 19 elements
with spherical surfaces only. The focal length is 494.99 mm at f/5.79, with a half field of 2.48
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.475 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.6407 | 5.9639 | 1.497 / 81.61 | element 1 |
| 2 | 479.5683 | 6.9529 | air |  |
| 3 | 80.8597 | 11.9755 | 1.437 / 95.1 | element 2 |
| 4 | 585.1357 | 6.0275 | air |  |
| 5 | 72.6166 | 2.5 | 1.6968 / 55.46 | element 3 |
| 6 | 58.8047 | 31.4706 | air |  |
| 7 | 68.7654 | 11.2371 | 1.437 / 95.1 | element 4 |
| 8 | -142.8542 | 2 | 1.7725 / 49.63 | element 5 |
| 9 | 77.6483 | 5.8849 | air |  |
| 10 | 50.6036 | 7.7034 | 1.437 / 95.1 | element 6 |
| 11 | 255.1568 | 23.4115 | air |  |
| 12 | 169.1233 | 1.4 | 1.883 / 40.81 | element 7 |
| 13 | 31.9189 | 7.9145 | 1.62004 / 36.3 | element 8 |
| 14 | -406.6786 | 5.1657 | air |  |
| 15 | 131.6201 | 0.9 | 1.497 / 81.61 | element 9 |
| 16 | 45.7614 | 26.7072 | air |  |
| 17 | infinity | 10.6662 | air | stop |
| 18 | 77.1288 | 3.0224 | 1.77047 / 29.74 | element 10 |
| 19 | -69.5028 | 0.9 | 1.59282 / 68.62 | element 11 |
| 20 | 47.7243 | 4.0951 | air |  |
| 21 | -266.3337 | 0.9 | 1.883 / 40.81 | element 12 |
| 22 | 50.7912 | 5.5666 | air |  |
| 23 | 28.3565 | 6.1268 | 1.6727 / 32.17 | element 13 |
| 24 | -106.0047 | 5.8834 | air |  |
| 25 | -62.5186 | 1 | 1.94594 / 17.98 | element 14 |
| 26 | 21.1671 | 5.8948 | 1.6727 / 32.17 | element 15 |
| 27 | -301.0473 | 0.2 | air |  |
| 28 | 48.3691 | 8.618 | 1.80809 / 22.76 | element 16 |
| 29 | -22.949 | 1 | 1.883 / 40.81 | element 17 |
| 30 | 43.1894 | 4.9693 | 1.7552 / 27.53 | element 18 |
| 31 | 674.8222 | 17.5497 | air |  |
| 32 | -34.211 | 1 | 1.90043 / 37.37 | element 19 |
| 33 | -54.5225 | 36.741297 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 494.99 | mm | 1.98 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 36.7468 | mm | 0.247 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
