# Telephoto lens, 11 elements, 87.029 mm, f/2.06

- lens: US9904040B2/example-2
- source: US9904040B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.029
- f_number: 2.06
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 87.029 mm at f/2.06, with a half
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
| 1 | 161.39134 | 4.2 | 1.51633 / 64.14 | element 1 |
| 2 | 18334.01582 | 1.5 | air |  |
| 3 | 79.87877 | 8 | 1.497 / 81.61 | element 2 |
| 4 | -334.84103 | 0.15 | air |  |
| 5 | 53.69107 | 7.26 | 1.53775 / 74.7 | element 3 |
| 6 | -181.44026 | 3 | 1.738 / 32.26 | element 4 |
| 7 | 104.94116 | 10 | air |  |
| 8 | infinity | 4 | air | stop |
| 9 | -93.44318 | 2.86 | 1.92286 / 20.88 | element 5 |
| 10 | -55.16805 | 1.5 | 1.59522 / 67.73 | element 6 |
| 11 | 39.06673 | 19.25 | air |  |
| 12 | 693.40515 | 4 | 1.53775 / 74.7 | element 7 |
| 13 | -59.94664 | 3 | air |  |
| 14 | 72.0074 | 10.01 | 1.804 / 46.58 | element 8 |
| 15 | -41.87081 | 1.35 | 1.6727 / 32.1 | element 9 |
| 16 | 30.01643 | 6.349 | air |  |
| 17 | 36.10244 | 7.2 | 1.804 / 46.58 | element 10 |
| 18 | -2613.83832 | 7.038 | air |  |
| 19 | 195.53579 | 1.35 | 1.51633 / 64.14 | element 11 |
| 20 | 39.48731 | 18 | air |  |
| 21 | infinity | 2.85 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.009278 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.029 | mm | 0.348 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 21.88 | mm | 0.0875 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
