# Zoom lens, 8 elements, 39 to 97 mm, f/3.6 to 9

- lens: US4720179A/embodiment-6
- source: US4720179A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 97
- f_number: 3.6 to 9
- half_field_deg: 28.5 to 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system for use with a
compact camera". It has 8 elements and one aspheric surface. The focal length is 39 to 97 mm at
f/3.6 to 9, with a half field of 28.5 to 12.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39 | 3.6 | 28.5 | 13.84 | 10.080651 |
| 2 | 60 | 5.6 | 19.8 | 7.99 | 28.908375 |
| 3 | 97 | 9 | 12.6 | 3.84 | 62.051397 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.587 | 1.77 | 1.6968 / 55.5 | element 1 |
| 2 | 66.847 | 1.89 | air |  |
| 3 | -20.327 | 1.41 | 1.83481 / 42.7 | element 2 |
| 4 | -103.024 | 0.32 | air |  |
| 5 | -49 | 6.69 | 1.72342 / 38 | element 3 |
| 6 | -22.896 | 2.99 | air |  |
| 7 | 31.605 | 4.25 | 1.51454 / 54.7 | element 4 |
| 8 | -11.453 | 2.5 | 1.80518 / 25.4 | element 5 |
| 9 | -19.53 | d9 | air |  |
| 10 | -60.655 | 3.43 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -17.536 | 1.37 | air |  |
| 12 | -15.251 | 1.63 | 1.834 / 37.2 | element 7 |
| 13 | -34.886 | 2.47 | air |  |
| 14 | -15.036 | 1.63 | 1.834 / 37.2 | element 8 |
| 15 | -91.81 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.7199E-05 | -6.4881E-08 | 1.9095E-09 | -9.6176E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.99 | mm | 0.116 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.29 | mm | 0.249 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
