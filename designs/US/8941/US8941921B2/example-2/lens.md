# Telephoto lens, 15 elements, 132.3 mm, f/1.8

- lens: US8941921B2/example-2
- source: US8941921B2
- example: Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 132.3
- f_number: 1.8
- half_field_deg: 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 15 elements with spherical surfaces only. The focal length
is 132.3 mm at f/1.8, with a half field of 9.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.7777 | 7 | 1.618 / 63.37 | element 1 |
| 2 | -496.3475 | 0.2 | air |  |
| 3 | 103.035 | 7 | 1.618 / 63.37 | element 2 |
| 4 | 361.8571 | 0.2 | air |  |
| 5 | 73.1998 | 12 | 1.49782 / 82.51 | element 3 |
| 6 | -276.4051 | 3 | 1.834807 / 42.72 | element 4 |
| 7 | 139.3412 | 8.016 | air |  |
| 8 | 82.008 | 2.5 | 1.60342 / 38.01 | element 5 |
| 9 | 36.2666 | 12 | 1.49782 / 82.51 | element 6 |
| 10 | -432.9076 | 3 | air |  |
| 11 | -322.8976 | 2.5 | 1.57957 / 53.71 | element 7 |
| 12 | 46.9288 | 5.14 | air |  |
| 13 | -1251.6819 | 4 | 1.84666 / 23.78 | element 8 |
| 14 | -88.6342 | 2 | 1.5168 / 64.11 | element 9 |
| 15 | 46.3513 | 15.826 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | 100.2261 | 2 | 1.6727 / 32.11 | element 10 |
| 18 | 35.6468 | 7.5 | 1.729157 / 54.66 | element 11 |
| 19 | -100.6435 | 2 | air |  |
| 20 | -149.036 | 4 | 1.84666 / 23.78 | element 12 |
| 21 | -46.1845 | 1.5 | 1.62374 / 47.05 | element 13 |
| 22 | 41.744 | 8.298 | air |  |
| 23 | 51.6961 | 7 | 1.729157 / 54.66 | element 14 |
| 24 | -53.1754 | 2 | 1.72825 / 28.46 | element 15 |
| 25 | 3202.3299 | 41.818328 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 132.3 | mm | 0.529 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 41.8 | mm | 0.167 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.2 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
