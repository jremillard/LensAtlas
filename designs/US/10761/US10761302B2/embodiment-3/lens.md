# Zoom lens, 17 elements, 25.2 to 294.41 mm, f/3.5 to 5.6

- lens: US10761302B2/embodiment-3
- source: US10761302B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.2 to 294.41
- f_number: 3.5 to 5.6
- half_field_deg: 36.72 to 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
17 elements and 3 aspheric surfaces. The focal length is 25.2 to 294.41 mm at f/3.5 to 5.6, with a
half field of 36.72 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.22 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d14 | d22 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 25.2 | 3.5 | 36.72 | 2.31 | 119.77 | 33.03 | 7.71 | 30.73 | 21.766712 |
| 2 | 125.05 | 4.97 | 9.8 | 84.23 | 37.85 | 5.78 | 18.47 | 47.22 | 21.78249 |
| 3 | 294.41 | 5.6 | 4.2 | 119.34 | 2.74 | 5.71 | 24.15 | 41.61 | 21.763841 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1329.166 | 4.82 | 1.9165 / 31.6 | element 1 |
| 2 | 172.812 | 16.3 | 1.497 / 81.5 | element 2 |
| 3 | -1244.76 | 0.44 | air |  |
| 4 | 225.197 | 9.86 | 1.59522 / 67.7 | element 3 |
| 5 | 1646.977 | 0.44 | air |  |
| 6 | 148.892 | 11.14 | 1.76385 / 48.5 | element 4 |
| 7 | 607.316 | d7 | air |  |
| 8 | 490.884 | 2.92 | 1.85135 / 40.1 | element 5 |
| 9 | 32.951 | 20.49 | air | asphere |
| 10 | -49.475 | 2.04 | 1.497 / 81.5 | element 6 |
| 11 | 235.305 | 0.44 | air |  |
| 12 | 110.81 | 6.72 | 1.92286 / 18.9 | element 7 |
| 13 | -1012.565 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 56.28 | 7.81 | 1.85135 / 40.1 | element 8 |
| 16 | 1120.278 | 8.73 | air | asphere |
| 17 | 109.248 | 2.19 | 2.001 / 29.1 | element 9 |
| 18 | 46.347 | 6.96 | 1.43875 / 94.9 | element 10 |
| 19 | -115.679 | 3.31 | air |  |
| 20 | 51.948 | 2.19 | 2.001 / 29.1 | element 11 |
| 21 | 29.396 | 7.59 | 1.618 / 63.3 | element 12 |
| 22 | -116.456 | d22 | air |  |
| 23 | -179.212 | 3.92 | 1.95906 / 17.5 | element 13 |
| 24 | -46.821 | 1.75 | 1.85135 / 40.1 | element 14 |
| 25 | 29.17 | d25 | air | asphere |
| 26 | 76.784 | 16.76 | 1.59522 / 67.7 | element 15 |
| 27 | -64.198 | 2.34 | 1.85478 / 24.8 | element 16 |
| 28 | -318.277 | 7.42 | air |  |
| 29 | 169.309 | 12.2 | 1.76802 / 49.2 | element 17 |
| 30 | -119.996 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | -0.0612019 | -8.16875E-07 | -2.92061E-10 | -2.34699E-13 |
| 16 | -884.476 | 1.65051E-06 | -1.93458E-10 | 0 |
| 25 | -1.11873 | 2.86232E-06 | -3.33756E-09 | 1.54669E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.2 | mm | 0.101 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 21.75 | mm | 0.087 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 125.05 | mm | 0.5 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.75 | mm | 0.087 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 294.41 | mm | 1.18 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 21.75 | mm | 0.147 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
