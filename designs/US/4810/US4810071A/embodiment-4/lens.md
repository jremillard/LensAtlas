# Zoom lens, 6 elements, 10 to 30 mm, f/1.8

- lens: US4810071A/embodiment-4
- source: US4810071A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10 to 30
- f_number: 1.8
- half_field_deg: 22.5 to 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Variable focal length lens system". It has
6 elements and one aspheric surface. The focal length is 10 to 30 mm at f/1.8, with a half field of
22.5 to 7.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 10 | 1.8 | 22.5 | 1.7 | 25.566 | 8.555422 |
| 2 | 30 | 1.8 | 7.5 | 26.873 | 0.4 | 8.541752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.167 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 16.2412 | 0.28 | air |  |
| 3 | 16.9111 | 4.3 | 1.62041 / 60.27 | element 2 |
| 4 | 52.8897 | d4 | air |  |
| 5 | 1632.099 | 1.4 | 1.62041 / 60.27 | element 3 |
| 6 | 13.4075 | d6 | air |  |
| 7 | 7.3872 | 3 | 1.7725 / 49.66 | element 4 |
| 8 | -102.5191 | 1 | air |  |
| 9 | infinity | 1.8511 | air | stop |
| 10 | -8.229 | 1 | 1.84666 / 23.78 | element 5, asphere |
| 11 | 19.1492 | 0.7 | air |  |
| 12 | -22.7118 | 1.8 | 1.7725 / 49.66 | element 6 |
| 13 | -5.7818 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.3282E-03 | -2.0372E-06 | -9.9698E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
