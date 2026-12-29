# Zoom lens, 8 elements, 39 to 138 mm, f/5.8 to 12.5

- lens: US6829100B2/embodiment-1
- source: US6829100B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 39 to 138
- f_number: 5.8 to 12.5
- half_field_deg: 28.4 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39 to 138 mm at f/5.8 to 12.5, with a half field of 28.4 to
8.8 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.69 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 5.8 | 28.4 | 2.7 | 3.5 | 14.61 | 9.082208 |
| 2 | 70 | 9 | 16.9 | 7.5 | 3.5 | 7.88 | 28.93486 |
| 3 | 90 | 10.6 | 13.3 | 11.4 | 3 | 5.91 | 38.63338 |
| 4 | 110 | 10.3 | 10.8 | 15 | 0.5 | 5.93 | 41.81179 |
| 5 | 138 | 12.5 | 8.8 | 16.5 | 0.5 | 4.2 | 56.1428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.934 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | -30.388 | 0.1 | air |  |
| 3 | 35.358 | 3.1 | 1.48749 / 70.2 | element 2 |
| 4 | -37.768 | d4 | air |  |
| 5 | -28.24 | 1 | 1.83481 / 42.7 | element 3 |
| 6 | 12.194 | 2.8 | 1.80436 / 25.1 | element 4 |
| 7 | 59.853 | d7 | air |  |
| 8 | 13.723 | 1.2 | 1.84666 / 23.8 | element 5 |
| 9 | 9.658 | 4.2 | 1.58636 / 60.9 | element 6 |
| 10 | -23.562 | d10 | air | asphere |
| 11 | 75.872 | 2.8 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -74.976 | 4.6 | air | asphere |
| 13 | -9.783 | 1.75 | 1.72785 / 53.2 | element 8 |
| 14 | -236.364 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 7.777E-05 | -2.2882E-07 | 0 |
| 11 | 0 | 8.1605E-05 | -1.5678E-06 | 1.4854E-08 |
| 12 | 0 | -1.4505E-05 | -1.133E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 110 | mm | 0.44 | printed | lens table of Embodiment 1 in text.md |
| f_5 | focal length | position 5 | 138 | mm | 0.552 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.08 | mm | 0.0363 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.94 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.6 | mm | 0.154 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 41.76 | mm | 0.167 | printed | lens table of Embodiment 1 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 56.12 | mm | 0.224 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Zoom positions: the patent describes two ways to move the lens groups between the same two ends.
  The position at 90 mm belongs to the first one (Table 1), those at 70 and 110 mm to the second one
  (Table 2).
