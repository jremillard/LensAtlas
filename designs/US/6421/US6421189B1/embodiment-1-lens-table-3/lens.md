# Telephoto lens, 6 elements, 196 mm, f/4.1

- lens: US6421189B1/embodiment-1-lens-table-3
- source: US6421189B1
- example: Embodiment 1 lens table 3, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196
- f_number: 4.1
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 6 elements with spherical surfaces only. The focal length is 196 mm at f/4.1, with a half field
of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.294 | 8.973 | 1.618 / 63.4 | element 1 |
| 2 | -1273.226 | 0.2 | air |  |
| 3 | 47.359 | 6.882 | 1.618 / 63.4 | element 2 |
| 4 | 152.181 | 1.586 | air |  |
| 5 | 643.05 | 6.337 | 1.62588 / 35.7 | element 3 |
| 6 | 34.001 | 14.27 | air |  |
| 7 | infinity | 2.508 | air | stop in the patent, stop |
| 8 | 958.298 | 4.686 | 1.80518 / 25.4 | 7 in the patent, element 4 |
| 9 | -177.154 | 2 | 1.66672 / 48.3 | 8 in the patent, element 5 |
| 10 | 76.143 | 39.759 | air | 9 in the patent |
| 11 | 134.386 | 3.93 | 1.48749 / 70.2 | 10 in the patent, element 6 |
| 12 | -236.192 | 98.870329 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196 | mm | 0.784 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 98.87 | mm | 0.395 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
