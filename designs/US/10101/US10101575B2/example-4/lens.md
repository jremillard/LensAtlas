# Zoom lens, 9 elements, 1.15 to 1.4 mm, f/6.2 to 7.53

- lens: US10101575B2/example-4
- source: US10101575B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.15 to 1.4
- f_number: 6.2 to 7.53
- half_field_deg: 45.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 1.15 to 1.4 mm at f/6.2 to 7.53, with a
half field of 45.16 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d15 | d27 |
|---|---|---|---|---|---|---|
| 1 | 1.15 | 6.2 | 79.955 | 0.31 | 1.72 | -0.098517 |
| 2 | 1.4 | 7.53 | 45.165 | 1.71 | 0.32 | -0.687291 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.883 / 40.76 | element 1 |
| 2 | 1.139 | 0.85 | air |  |
| 3 | infinity | 0.4 | 1.521 / 65.12 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | -3.688 | 1.52 | 1.58144 / 40.75 | element 2 |
| 6 | -2.511 | 0.3 | air |  |
| 7 | 19.344 | 0.8 | 1.58144 / 40.75 | element 3 |
| 8 | -1.041 | 0.3 | 1.95906 / 17.47 | element 4 |
| 9 | -1.693 | 0.05 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 0.3 | 1.7725 / 49.6 | element 5 |
| 13 | 1.124 | 0.55 | 1.72825 / 28.46 | element 6 |
| 14 | 3.702 | 0.1 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 4.569 | 1.15 | 1.816 / 46.62 | element 7 |
| 17 | -6.842 | 0.05 | air |  |
| 18 | 3.908 | 1.53 | 1.618 / 63.33 | element 8 |
| 19 | -2.836 | 0.35 | 1.95906 / 17.47 | element 9 |
| 20 | 8.387 | 0.09 | air |  |
| 21 | infinity | 0.1 | air |  |
| 22 | infinity | 0.4 | 1.523 / 58.59 |  |
| 23 | infinity | 0.81 | air |  |
| 24 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.01 | 1.513 / 64.01 |  |
| 26 | infinity | 0.65 | 1.5051 / 63.26 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.15 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Field: half of the printed full angles. The table prints 59.91 for the first one, which must be
  159.91: the plots and the other examples have about 160.
