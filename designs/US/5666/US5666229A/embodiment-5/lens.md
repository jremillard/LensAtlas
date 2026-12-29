# Zoom lens, 10 elements, 39.116 to 111.489 mm, f/4.3 to 8.2

- lens: US5666229A/embodiment-5
- source: US5666229A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.116 to 111.489
- f_number: 4.3 to 8.2
- half_field_deg: 29.4 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 10
elements with spherical surfaces only. The focal length is 39.116 to 111.489 mm at f/4.3 to 8.2,
with a half field of 29.4 to 10.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d10 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.1162 | 4.3 | 29.4 | 2.0592 | 3.7321 | 2.3167 | 15.0631 | 9.683669 |
| 2 | 63.6382 | 5.8 | 18.4 | 9.0674 | 2.834 | 3.2148 | 8.0602 | 24.89118 |
| 3 | 111.4891 | 8.2 | 10.7 | 15.3955 | 1.4407 | 4.6081 | 1.7269 | 51.31432 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.0989 | 1.52 | 1.80518 / 25.35 | element 1 |
| 2 | 17.1367 | 0.633 | air |  |
| 3 | 16.681 | 4.18 | 1.5168 / 64.1 | element 2 |
| 4 | -1168.1795 | d4 | air |  |
| 5 | -26.4996 | 1.267 | 1.79688 / 45.37 | element 3 |
| 6 | 12.0983 | 0.633 | air |  |
| 7 | 13.1901 | 2.407 | 1.80518 / 25.35 | element 4 |
| 8 | 71.0524 | d8 | air |  |
| 9 | -132.9741 | 1.9 | 1.77279 / 49.45 | element 5 |
| 10 | -30.5999 | d10 | air |  |
| 11 | infinity | 1.9 | air | stop |
| 12 | 46.2375 | 3.926 | 1.5186 / 69.98 | element 6 |
| 13 | -8.9901 | 1.52 | 1.80518 / 25.35 | element 7 |
| 14 | -14.7818 | d14 | air |  |
| 15 | -181.2302 | 3.167 | 1.80518 / 25.35 | element 8 |
| 16 | -25.2922 | 0.127 | air |  |
| 17 | -41.3488 | 1.392 | 1.84042 / 43.35 | element 9 |
| 18 | 137.0659 | 4.813 | air |  |
| 19 | -15.252 | 1.52 | 1.713 / 53.93 | element 10 |
| 20 | -103.1714 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1162 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 63.6382 | mm | 0.255 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 111.4891 | mm | 0.446 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.6502 | mm | 0.0386 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.8256 | mm | 0.0993 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.1683 | mm | 0.205 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
