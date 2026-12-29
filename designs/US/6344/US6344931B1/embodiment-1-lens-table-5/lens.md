# Zoom lens, 8 elements, 8.5 to 25 mm, f/2.6 to 3.9

- lens: US6344931B1/embodiment-1-lens-table-5
- source: US6344931B1
- example: Embodiment 1 lens table 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.5 to 25
- f_number: 2.6 to 3.9
- half_field_deg: 34.4 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 8.5 to 25 mm at f/2.6 to 3.9, with a half
field of 34.4 to 12.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 2.6 | 34.4 | 2 | 23.51 | 4.92 | 0.000455 |
| 2 | 14.5 | 3 | 20.7 | 10.46 | 11.31 | 8.65 | 0.007335 |
| 3 | 25 | 3.9 | 12.3 | 12.38 | 1.99 | 16.05 | 0.009158 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.333 | 3.88 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 30.85 | 1.2 | 1.883 / 40.8 | element 2 |
| 4 | 9.204 | 6.69 | air |  |
| 5 | -33.783 | 1 | 1.54814 / 45.8 | element 3 |
| 6 | 10.269 | 3.82 | 1.72825 / 28.5 | element 4 |
| 7 | 226.589 | d7 | air |  |
| 8 | infinity | 1 | air | stop in the patent, stop |
| 9 | 15.33 | 2.34 | 1.6516 / 58.5 | 8 in the patent, element 5, asphere |
| 10 | -91.099 | 0.1 | air | 9 in the patent |
| 11 | 9.391 | 3.01 | 1.48749 / 70.2 | 10 in the patent, element 6 |
| 12 | 35.534 | 1.84 | 1.84666 / 23.8 | 11 in the patent, element 7 |
| 13 | 9.347 | 1.9 | air | 12 in the patent |
| 14 | 48.659 | 1.79 | 1.58913 / 61.2 | 13 in the patent, element 8, asphere |
| 15 | -32.597 | d15 | air | 14 in the patent, asphere |
| 16 | infinity | 15 | 1.51633 / 64.1 | 15 in the patent |
| 17 | infinity | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -2.497E-05 | -1.022E-07 | 0 |
| 14 | 0 | -1.051E-04 | 1.053E-05 | -5.34E-08 |
| 15 | 0 | 8.322E-05 | 1.213E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 14.81 | mm | 0.0592 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.54 | mm | 0.0742 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| f_3 | focal length | position 3 | 25 | mm | 0.1 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 25.94 | mm | 0.104 | printed | lens table of Embodiment 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
