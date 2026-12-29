# Zoom lens, 8 elements, 39.28 to 195 mm, f/5.8 to 13.8

- lens: US6657792B2/embodiment-2
- source: US6657792B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.28 to 195
- f_number: 5.8 to 13.8
- half_field_deg: 28.1 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39.28 to 195 mm at f/5.8 to 13.8, with a half field of 28.1
to 6.3 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 39.28 | 5.8 | 28.1 | 2.5 | 4 | 14.31 | 9.429235 |
| 2 | 90 | 11.4 | 13.4 | 11.56 | 4 | 5.25 | 39.91394 |
| 3 | 90 | 11.7 | 13 | 11.71 | 0.5 | 8.6 | 31.50126 |
| 4 | 195 | 13.8 | 6.3 | 17.46 | 0.5 | 2.85 | 84.52823 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.738 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -41.865 | 0.1 | air |  |
| 3 | 42.018 | 3 | 1.618 / 63.4 | element 2 |
| 4 | -51.984 | d4 | air |  |
| 5 | -30.566 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 11.699 | 2.8 | 1.84666 / 23.8 | element 4 |
| 7 | 76.261 | d7 | air |  |
| 8 | 13.347 | 1.2 | 1.84666 / 23.8 | element 5 |
| 9 | 8.79 | 5.92 | 1.58636 / 60.9 | element 6 |
| 10 | -24.896 | d10 | air | asphere |
| 11 | 42.658 | 2.9 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -218.83 | 5.05 | air | asphere |
| 13 | -9.753 | 1.5 | 1.72916 / 54.7 | element 8 |
| 14 | -508.814 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 6.4024E-05 | -2.6444E-07 | 0 |
| 11 | 0 | 4.424E-05 | -6.3486E-07 | 1.1841E-08 |
| 12 | 0 | -5.9001E-05 | -3.062E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.28 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 90 | mm | 0.36 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 195 | mm | 0.78 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.44 | mm | 0.0378 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.92 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 31.53 | mm | 0.126 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 84.52 | mm | 0.338 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Zoom positions 2 and 3 have the same focal length. There the distance between the second and third
  lens group changes from the longer to the shorter value.
