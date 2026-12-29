# Zoom lens, 7 elements, 29 to 112 mm, f/5.2 to 12

- lens: US6353507B1/embodiment-4
- source: US6353507B1
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 112
- f_number: 5.2 to 12
- half_field_deg: 36.4 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens systems". It has 7
elements and 3 aspheric surfaces. The focal length is 29 to 112 mm at f/5.2 to 12, with a half field
of 36.4 to 10.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 29 | 5.2 | 36.4 | 5.2 | 10.19 | 8.620158 |
| 2 | 50 | 6.9 | 23.7 | 5.26 | 4.35 | 29.104427 |
| 3 | 112 | 12 | 10.9 | 0.73 | 2.06 | 73.951254 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.455 | 1.2 | 1.77082 / 50.1 | element 1, asphere |
| 2 | -150.393 | 1.75 | 1.70294 / 29.3 | element 2 |
| 3 | -60.304 | d3 | air |  |
| 4 | 16.257 | 5 | 1.48749 / 70.2 | element 3 |
| 5 | -10.402 | 1.5 | 1.845 / 55.1 | element 4 |
| 6 | -71.269 | 0.3 | air |  |
| 7 | 49.72 | 2.83 | 1.73077 / 40.5 | element 5 |
| 8 | -18.24 | 0.75 | air | asphere |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | -46.596 | 2.69 | 1.58547 / 29.9 | 9 in the patent, element 6, asphere |
| 11 | -20.932 | 4.74 | air | 10 in the patent |
| 12 | -10.149 | 1.4 | 1.7844 / 48 | 11 in the patent, element 7 |
| 13 | -121.513 | d13 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 7.341E-06 | 7.306E-08 | 0 |
| 8 | 0 | 5.051E-05 | -1.98E-07 | 2.653E-09 |
| 10 | 0 | 3.781E-05 | -2.031E-07 | 6.358E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.62 | mm | 0.0345 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.1 | mm | 0.116 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 112 | mm | 0.448 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.04 | mm | 0.296 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
