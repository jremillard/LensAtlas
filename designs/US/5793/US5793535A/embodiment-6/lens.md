# Zoom lens, 10 elements, 39.3 to 155 mm, f/4.5 to 12.5

- lens: US5793535A/embodiment-6
- source: US5793535A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 155
- f_number: 4.5 to 12.5
- half_field_deg: 28.2 to 7.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens having high zoom
ratio". It has 10 elements and 2 aspheric surfaces. The focal length is 39.3 to 155 mm at f/4.5 to
12.5, with a half field of 28.2 to 7.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.5 | 28.2 | 3.31 | 17.71 | 10.986452 |
| 2 | 103.99 | 9.3 | 11.5 | 16.89 | 5.4 | 56.166524 |
| 3 | 155 | 12.5 | 7.8 | 20.09 | 2.3 | 90.901363 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.609 | 2 | 1.801 / 35 | element 1 |
| 2 | 259.597 | 3.61 | 1.56732 / 42.8 | element 2 |
| 3 | -22.348 | 0.1 | air |  |
| 4 | 35.4 | 3.69 | 1.48749 / 70.2 | element 3 |
| 5 | -91.937 | d5 | air |  |
| 6 | -16.232 | 1.5 | 1.83481 / 42.7 | element 4 |
| 7 | 19.9 | 3.86 | 1.84666 / 23.8 | element 5 |
| 8 | 121.9 | 0.1 | air |  |
| 9 | 21.918 | 2.6 | 1.84666 / 23.8 | element 6 |
| 10 | 13.858 | 2.58 | 1.56883 / 56.3 | element 7 |
| 11 | -42.285 | 0.1 | air |  |
| 12 | 96.536 | 2.63 | 1.58913 / 61.2 | element 8 |
| 13 | -18.711 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop in the patent, stop |
| 15 | -38.445 | 2.32 | 1.58547 / 29.9 | 14 in the patent, element 9, asphere |
| 16 | -20.798 | 3.17 | air | 15 in the patent |
| 17 | -13 | 2 | 1.618 / 63.4 | 16 in the patent, element 10 |
| 18 | 85.936 | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | 4.4408E-05 | -9.1376E-08 | 1.7896E-09 |
| 15 | 0 | 3.7413E-05 | -7.6145E-08 | 1.7857E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.99 | mm | 0.044 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 103.99 | mm | 0.416 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.15 | mm | 0.225 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 155 | mm | 0.62 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 91 | mm | 0.364 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
