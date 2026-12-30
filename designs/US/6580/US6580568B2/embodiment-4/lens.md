# Telephoto lens, 7 elements, 292.5 mm, f/4.6

- lens: US6580568B2/embodiment-4
- source: US6580568B2
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.5
- f_number: 4.6
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Pentax Corporation from the patent "Telephoto lens system". It has 7 elements
with spherical surfaces only. The focal length is 292.5 mm at f/4.6, with a half field of 6.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.293 | 9.8 | 1.48749 / 70.2 | element 1 |
| 2 | -249.108 | 0.5 | air |  |
| 3 | 76.908 | 9.2 | 1.497 / 81.6 | element 2 |
| 4 | 4205.713 | 1.496 | air |  |
| 5 | -352.773 | 3.5 | 1.65412 / 39.7 | element 3 |
| 6 | 93.82 | 32.767 | air |  |
| 7 | 2620.507 | 3.2 | 1.66998 / 39.3 | element 4 |
| 8 | 61.255 | 9.822 | air |  |
| 9 | 74.668 | 5.8 | 1.80518 / 25.4 | element 5 |
| 10 | 147.781 | 29.148 | air |  |
| 11 | infinity | 1.6 | air | stop in the patent, stop |
| 12 | 4057.146 | 5.4 | 1.6485 / 53 | 11 in the patent, element 6 |
| 13 | -88.389 | 36.205 | air | 12 in the patent |
| 14 | -64.909 | 2.9 | 1.8044 / 39.6 | 13 in the patent, element 7 |
| 15 | -157.044 | 114.432573 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.5 | mm | 1.17 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 114.42 | mm | 0.458 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
