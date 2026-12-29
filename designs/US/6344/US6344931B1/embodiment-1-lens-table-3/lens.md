# Zoom lens, 8 elements, 8.5 to 32.5 mm, f/2.8 to 5.2

- lens: US6344931B1/embodiment-1-lens-table-3
- source: US6344931B1
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 32.5
- f_number: 2.8 to 5.2
- half_field_deg: 34.5 to 9.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 8.5 to 32.5 mm at f/2.8 to 5.2, with a half
field of 34.5 to 9.6 degrees. The table gives 3 positions.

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
| 1 | 8.5 | 2.8 | 34.5 | 2 | 28.07 | 8.72 | 0.013081 |
| 2 | 16.5 | 3.5 | 18.5 | 11.37 | 12.29 | 15.13 | 0.01972 |
| 3 | 32.5 | 5.2 | 9.6 | 5.67 | 1.7 | 31.43 | 0.019287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.024 | 3.34 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 21.621 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 8.642 | 4.6 | air |  |
| 5 | -37.411 | 1.2 | 1.7865 / 50 | element 3 |
| 6 | 26.915 | 1.51 | air |  |
| 7 | 19.048 | 2.35 | 1.84666 / 23.8 | element 4 |
| 8 | 77.188 | d8 | air |  |
| 9 | infinity | 1 | air | stop in the patent, stop |
| 10 | 12.432 | 2.71 | 1.48749 / 70.2 | 9 in the patent, element 5, asphere |
| 11 | -57.067 | 0.12 | air | 10 in the patent |
| 12 | 11.653 | 3.42 | 1.48749 / 70.2 | 11 in the patent, element 6 |
| 13 | 16.341 | 1 | 1.84666 / 23.8 | 12 in the patent, element 7 |
| 14 | 8.204 | 1.13 | air | 13 in the patent |
| 15 | 47.025 | 2.09 | 1.58913 / 61.2 | 14 in the patent, element 8, asphere |
| 16 | -20.415 | d16 | air | 15 in the patent |
| 17 | infinity | 15 | 1.51633 / 64.1 | 16 in the patent |
| 18 | infinity | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -1.048E-04 | -5.448E-07 | -3.194E-09 |
| 15 | 0 | 5.578E-05 | 1.303E-06 | 5.122E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 18.61 | mm | 0.0744 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 25.02 | mm | 0.1 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 32.5 | mm | 0.13 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 41.32 | mm | 0.165 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
