# Zoom lens, 10 elements, 46 to 78 mm, f/4 to 6.7

- lens: US6212018B1/embodiment-2
- source: US6212018B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46 to 78
- f_number: 4 to 6.7
- half_field_deg: 36.3 to 24.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Zoom lens system". It has 10 elements
and one aspheric surface. The focal length is 46 to 78 mm at f/4 to 6.7, with a half field of 36.3
to 24.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 46 | 4 | 36.3 | 13.08 | 18.623413 |
| 2 | 55 | 4.7 | 32.1 | 8.49 | 30.336445 |
| 3 | 78 | 6.7 | 24.2 | 1.58 | 60.244518 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.699 | 2 | 1.60232 / 62.9 | element 1 |
| 2 | 18.75 | 6.41 | air |  |
| 3 | 183 | 2.6 | 1.49 / 69.8 | element 2 |
| 4 | -356.636 | 1.63 | air |  |
| 5 | 46.709 | 2.9 | 1.62856 / 54.5 | element 3 |
| 6 | 96.903 | 4.93 | air |  |
| 7 | 19.522 | 3 | 1.6761 / 51.7 | element 4 |
| 8 | 26.1 | 8.71 | air |  |
| 9 | infinity | 1.52 | air | stop in the patent, stop |
| 10 | 33.429 | 4.26 | 1.51633 / 64.1 | 9 in the patent, element 5 |
| 11 | -31.236 | 1.4 | 1.80518 / 25.4 | 10 in the patent, element 6 |
| 12 | 714.43 | 1 | air | 11 in the patent |
| 13 | -315.457 | 2.2 | 1.73077 / 40.5 | 12 in the patent, element 7 |
| 14 | -31.281 | d14 | air | 13 in the patent, asphere |
| 15 | -102.437 | 3.8 | 1.62516 / 35.6 | 14 in the patent, element 8 |
| 16 | -24.253 | 1 | air | 15 in the patent |
| 17 | -37.406 | 1.6 | 1.77913 / 52 | 16 in the patent, element 9 |
| 18 | -116.511 | 4.72 | air | 17 in the patent |
| 19 | -18.335 | 2 | 1.7725 / 49.6 | 18 in the patent, element 10 |
| 20 | -75.376 | d20 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 1.586E-05 | 2.594E-08 | 2.678E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46 | mm | 0.184 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.63 | mm | 0.0745 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.33 | mm | 0.121 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.22 | mm | 0.241 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
