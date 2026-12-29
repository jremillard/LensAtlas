# Telephoto lens, 6 elements, 196 mm, f/4.1

- lens: US6421189B1/embodiment-1-lens-table-4
- source: US6421189B1
- example: Embodiment 1 lens table 4, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196
- f_number: 4.1
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 6 elements with spherical surfaces only. The focal length is 196 mm at f/4.1, with a half field
of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.145 | 8.862 | 1.618 / 63.4 | element 1 |
| 2 | -2034.433 | 0.2 | air |  |
| 3 | 46.683 | 10.227 | 1.618 / 63.4 | element 2 |
| 4 | 173.132 | 1.049 | air |  |
| 5 | 431.908 | 8 | 1.64769 / 33.8 | element 3 |
| 6 | 33.128 | 9.949 | air |  |
| 7 | infinity | 2 | air | stop in the patent, stop |
| 8 | 342.632 | 5 | 1.80518 / 25.4 | 7 in the patent, element 4 |
| 9 | -127.145 | 2 | 1.79952 / 42.2 | 8 in the patent, element 5 |
| 10 | 82.23 | 39.839 | air | 9 in the patent |
| 11 | 120.7 | 7.874 | 1.48749 / 70.2 | 10 in the patent, element 6 |
| 12 | -246.139 | 94.998601 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196 | mm | 0.784 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 95 | mm | 0.38 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
