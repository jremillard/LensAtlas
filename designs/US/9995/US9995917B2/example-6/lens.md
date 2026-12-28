# Camera lens, 15 elements, 10 mm, f/2.48

- lens: US9995917B2/example-6
- source: US9995917B2
- example: Example 6, TABLE-US-00011 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.48
- half_field_deg: 18.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 10 mm at
f/2.48, with a half field of 18.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.3808 | 0.811 | 1.84666 / 23.78 | element 1 |
| 2 | 17.8785 | 2.598 | 1.7725 / 49.6 | element 2 |
| 3 | -149.785 | 0.057 | air |  |
| 4 | 16.2454 | 1.89 | 1.79952 / 42.22 | element 3 |
| 5 | 99.9704 | 0.659 | air |  |
| 6 | 36.8176 | 0.577 | 1.618 / 63.33 | element 4 |
| 7 | 7.3686 | 2.361 | air |  |
| 8 | -17.6091 | 0.58 | 1.618 / 63.33 | element 5 |
| 9 | 7.8685 | 1.226 | 1.8 / 29.85 | element 6 |
| 10 | 26.7206 | 8.618 | air |  |
| 11 | -8.5721 | 0.58 | 1.834 / 37.16 | element 7 |
| 12 | 13.5215 | 2.443 | 1.57501 / 41.5 | element 8 |
| 13 | -14.1398 | 0.437 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 50.5887 | 2.127 | 1.84666 / 23.78 | element 9 |
| 16 | -34.9812 | 6.647 | air |  |
| 17 | 13.6384 | 3.262 | 1.497 / 81.54 | element 10 |
| 18 | -39.6005 | 3.126 | air |  |
| 19 | -54.1676 | 0.464 | 1.744 / 44.78 | element 11 |
| 20 | 9.0886 | 3.305 | 1.497 / 81.54 | element 12 |
| 21 | -14.8285 | 0.057 | air |  |
| 22 | 64.8979 | 1.241 | 1.58913 / 61.14 | element 13 |
| 23 | -33.2219 | 0.847 | air |  |
| 24 | -12.6101 | 0.461 | 1.8061 / 33.27 | element 14 |
| 25 | -46.0468 | 0.427 | air |  |
| 26 | 27.3313 | 2.042 | 1.62299 / 58.16 | element 15 |
| 27 | -27.487 | 5.206 | air |  |
| 28 | infinity | 21.053 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.00296 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
