# Zoom lens, 8 elements, 8.5 to 21 mm, f/2.8 to 4.2

- lens: US6344931B1/embodiment-1-lens-table-4
- source: US6344931B1
- example: Embodiment 1 lens table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 21
- f_number: 2.8 to 4.2
- half_field_deg: 34.4 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and one aspheric surface. The focal length is 8.5 to 21 mm at f/2.8 to 4.2, with a half
field of 34.4 to 14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 2.8 | 34.4 | 2 | 15.98 | 3.43 | 0.008317 |
| 2 | 13.5 | 3.3 | 22.3 | 6.1 | 7.72 | 7.6 | 0.003942 |
| 3 | 21 | 4.2 | 14.7 | 4.81 | 2 | 14.6 | 0.008726 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.86 | 3 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 21.285 | 1.2 | 1.7725 / 49.6 | element 2 |
| 4 | 7.768 | 5.61 | air |  |
| 5 | -59.976 | 1 | 1.816 / 46.6 | element 3 |
| 6 | 17.5 | 0.83 | air |  |
| 7 | 14.434 | 2.21 | 1.84666 / 23.8 | element 4 |
| 8 | 51.581 | d8 | air |  |
| 9 | infinity | 1 | air | stop in the patent, stop |
| 10 | 15.595 | 2.36 | 1.58913 / 61.2 | 9 in the patent, element 5, asphere |
| 11 | -24.261 | 0.19 | air | 10 in the patent |
| 12 | 9.692 | 2.96 | 1.48749 / 70.2 | 11 in the patent, element 6 |
| 13 | 28.962 | 2.61 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | 7.483 | 1.76 | air | 13 in the patent |
| 15 | 39.912 | 1.88 | 1.58913 / 61.2 | 14 in the patent, element 8 |
| 16 | -19.385 | d16 | air | 15 in the patent |
| 17 | infinity | 15 | 1.51633 / 64.1 | 16 in the patent |
| 18 | infinity | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -9.841E-05 | -1.984E-07 | -3.64E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 13.32 | mm | 0.0533 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.49 | mm | 0.07 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Embodiment 1 lens table 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 24.49 | mm | 0.098 | printed | lens table of Embodiment 1 lens table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
