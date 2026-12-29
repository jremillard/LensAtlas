# Zoom lens, 9 elements, 29 to 87 mm, f/3.6 to 9.3

- lens: US5587841A/embodiment-1
- source: US5587841A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 87
- f_number: 3.6 to 9.3
- half_field_deg: 37.4 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 29 to 87 mm at f/3.6 to 9.3, with a half field
of 37.4 to 13.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 37.4 | 2.38 | 11.56 | 8.387065 |
| 2 | 50 | 5.8 | 23.1 | 9.3 | 5.44 | 26.538805 |
| 3 | 87 | 9.3 | 13.8 | 17.25 | 1.5 | 55.690132 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.105 | 1.49 | 1.84666 / 23.8 | element 1 |
| 2 | -103.298 | 0.1 | air |  |
| 3 | 168.248 | 2.5 | 1.804 / 46.6 | element 2 |
| 4 | -55.228 | d4 | air |  |
| 5 | -18.337 | 1.34 | 1.83481 / 42.7 | element 3 |
| 6 | 13.552 | 3.4 | 1.80518 / 25.4 | element 4 |
| 7 | -89.886 | 0.39 | air |  |
| 8 | 22.623 | 4.12 | 1.48749 / 70.2 | element 5 |
| 9 | -10.914 | 2.19 | 1.84666 / 23.8 | element 6 |
| 10 | -50.413 | 1.07 | air |  |
| 11 | 56.681 | 2.85 | 1.73077 / 40.5 | element 7 |
| 12 | -16.274 | 0.74 | air | asphere |
| 13 | infinity | d13 | air | stop in the patent, stop |
| 14 | -106.115 | 2.85 | 1.58547 / 29.9 | 13 in the patent, element 8, asphere |
| 15 | -28.684 | 4.08 | air | 14 in the patent |
| 16 | -11.904 | 1.39 | 1.7725 / 49.6 | 15 in the patent, element 9 |
| 17 | 691.199 | d17 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 5.8377E-05 | -6.7182E-08 | 1.8937E-09 |
| 14 | 0 | 5.0282E-05 | 6.3151E-08 | 1.3732E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.39 | mm | 0.0336 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.53 | mm | 0.106 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.62 | mm | 0.222 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
