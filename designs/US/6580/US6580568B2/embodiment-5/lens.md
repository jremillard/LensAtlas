# Telephoto lens, 7 elements, 273 mm, f/4.6

- lens: US6580568B2/embodiment-5
- source: US6580568B2
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 273
- f_number: 4.6
- half_field_deg: 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Pentax Corporation from the patent "Telephoto lens system". It has 7 elements
with spherical surfaces only. The focal length is 273 mm at f/4.6, with a half field of 7.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.023 | 9.4 | 1.48749 / 70.2 | element 1 |
| 2 | -253.508 | 0.5 | air |  |
| 3 | 70.468 | 9.1 | 1.497 / 81.6 | element 2 |
| 4 | 2057.722 | 1.435 | air |  |
| 5 | -361.236 | 3.4 | 1.65412 / 39.7 | element 3 |
| 6 | 84.602 | 27.866 | air |  |
| 7 | 14526.827 | 3.1 | 1.66998 / 39.3 | element 4 |
| 8 | 60.523 | 10.153 | air |  |
| 9 | 75.331 | 5.7 | 1.80518 / 25.4 | element 5 |
| 10 | 152.136 | 27.858 | air |  |
| 11 | 1118.083 | 5.4 | 1.6485 / 53 | element 6 |
| 12 | -86.435 | 12.114 | air |  |
| 13 | infinity | 22.813 | air | stop in the patent, stop |
| 14 | -62.331 | 2.7 | 1.8044 / 39.6 | 13 in the patent, element 7 |
| 15 | -157.758 | 108.473252 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 273 | mm | 1.09 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 108.46 | mm | 0.434 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
