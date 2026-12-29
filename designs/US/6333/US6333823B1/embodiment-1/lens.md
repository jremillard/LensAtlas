# Zoom lens, 9 elements, 8.5 to 24.35 mm, f/2.8 to 4.5

- lens: US6333823B1/embodiment-1
- source: US6333823B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 24.35
- f_number: 2.8 to 4.5
- half_field_deg: 28.5 to 10.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and one aspheric surface. The focal length is 8.5 to 24.35 mm at f/2.8 to 4.5, with a half
field of 28.5 to 10.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 2.8 | 28.5 | 2.8 | 23.921 | 9.922 | 5.025 | -0.000002 |
| 2 | 10.5 | 3 | 23.3 | 6.401 | 20.32 | 8.833 | 6.114 | 0.00029 |
| 3 | 24.35 | 4.5 | 10.4 | 14.499 | 12.222 | 0.97 | 13.977 | 0.000182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.696 | 5.937 | 1.48749 / 70.2 | element 1 |
| 2 | 167.538 | d2 | air |  |
| 3 | 18.38 | 1.8 | 1.804 / 46.6 | element 2 |
| 4 | 7.732 | 4.964 | air |  |
| 5 | -30.66 | 1.7 | 1.7725 / 49.6 | element 3 |
| 6 | 48.086 | 0.1 | air |  |
| 7 | 14.769 | 2.353 | 1.84666 / 23.8 | element 4 |
| 8 | 22.47 | d8 | air |  |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | 20.617 | 2.448 | 1.744 / 44.8 | 9 in the patent, element 5 |
| 11 | -53.552 | 0.1 | air | 10 in the patent |
| 12 | 12.066 | 3.3 | 1.51633 / 64.1 | 11 in the patent, element 6 |
| 13 | -22.254 | 1.8 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | -1697.493 | 5.213 | air | 13 in the patent |
| 15 | -59.214 | 1.6 | 1.80518 / 25.4 | 14 in the patent, element 8 |
| 16 | 7.5 | 2.427 | air | 15 in the patent |
| 17 | 11.763 | 2.8 | 1.72151 / 29.2 | 16 in the patent, element 9, asphere |
| 18 | -43.306 | d18 | air | 17 in the patent |
| 19 | infinity | 3.79 | 1.51633 / 64.1 | 18 in the patent |
| 20 | infinity | d20 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | -6.054E-05 | -9.024E-07 | 2.034E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 24.35 | mm | 0.0974 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
