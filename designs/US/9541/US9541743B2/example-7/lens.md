# Camera lens, 14 elements, 10 mm, f/2.5

- lens: US9541743B2/example-7
- source: US9541743B2
- example: Example 7, TABLE-US-00014 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 10 mm at
f/2.5, with a half field of 28.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.1363 | 3.632 | 1.62299 / 58.16 | element 1 |
| 2 | -1316.2876 | 0.614 | air |  |
| 3 | 33.0425 | 1.025 | 1.63854 / 55.38 | element 2 |
| 4 | 15.6313 | 3.864 | air |  |
| 5 | 378.8269 | 0.885 | 1.72342 / 37.95 | element 3 |
| 6 | 22.6357 | 3.917 | air |  |
| 7 | -25.7503 | 0.774 | 1.618 / 63.33 | element 4 |
| 8 | 25.7503 | 6.511 | air |  |
| 9 | 53.8423 | 0.924 | 1.74077 / 27.79 | element 5 |
| 10 | 15.7094 | 8.168 | 1.738 / 32.26 | element 6 |
| 11 | -36.5776 | 31.331 | air |  |
| 12 | 43.9205 | 2.554 | 1.51823 / 58.9 | element 7 |
| 13 | -72.8993 | 9.979 | air |  |
| 14 | infinity | 4.836 | air | stop |
| 15 | -29.9496 | 0.58 | 1.7725 / 49.6 | element 8 |
| 16 | -73.3444 | 8.827 | air |  |
| 17 | 228.24 | 0.58 | 1.8061 / 33.27 | element 9 |
| 18 | 16.9946 | 0.088 | air |  |
| 19 | 18.1462 | 5.615 | 1.497 / 81.61 | element 10 |
| 20 | -9.2265 | 0.064 | air |  |
| 21 | -9.093 | 0.658 | 1.83481 / 42.73 | element 11 |
| 22 | 51.994 | 3.806 | 1.62004 / 36.26 | element 12 |
| 23 | -21.5508 | 0.783 | air |  |
| 24 | infinity | 4.178 | 1.497 / 81.61 | element 13 |
| 25 | -15.0657 | 0.231 | air |  |
| 26 | 38.3182 | 1.978 | 1.70154 / 41.24 | element 14 |
| 27 | infinity | 8.756 | air |  |
| 28 | infinity | 33.853 | 1.51633 / 64.14 |  |
| 29 | infinity | 1.451 | 1.50847 / 61.19 |  |
| 30 | infinity | 0.003394 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
