# Zoom lens, 10 elements, 45 mm, f/3.7 to 6.7

- lens: US6212018B1/embodiment-3
- source: US6212018B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 45 to 80
- f_number: 3.7 to 6.7
- half_field_deg: 36.8 to 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Zoom lens system". It has 10 elements
and one aspheric surface. The focal length is 45 to 80 mm at f/3.7 to 6.7, with a half field of 36.8
to 23.6 degrees. The table gives 3 positions.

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
| 1 | 45 | 3.7 | 36.8 | 14.29 | 17.210466 |
| 2 | 55 | 4.6 | 32.1 | 9.2 | 30.028619 |
| 3 | 80 | 6.7 | 23.6 | 2.04 | 62.081411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.601 | 2 | 1.58939 / 64.3 | element 1 |
| 2 | 18.757 | 6.43 | air |  |
| 3 | 184.923 | 2.6 | 1.49 / 69.8 | element 2 |
| 4 | -740.971 | 2.19 | air |  |
| 5 | 46.445 | 2.9 | 1.57999 / 58.2 | element 3 |
| 6 | 96.021 | 6.36 | air |  |
| 7 | 19.788 | 3 | 1.66487 / 49.4 | element 4 |
| 8 | 26.141 | 9.02 | air |  |
| 9 | infinity | 1.5 | air | stop in the patent, stop |
| 10 | 33.215 | 3.44 | 1.51633 / 64.1 | 9 in the patent, element 5 |
| 11 | -31.886 | 1.4 | 1.80518 / 25.4 | 10 in the patent, element 6 |
| 12 | 700.056 | 1 | air | 11 in the patent |
| 13 | -312.703 | 2.2 | 1.73077 / 40.5 | 12 in the patent, element 7 |
| 14 | -31.528 | d14 | air | 13 in the patent, asphere |
| 15 | -108.171 | 3.8 | 1.62101 / 36 | 14 in the patent, element 8 |
| 16 | -24.16 | 1 | air | 15 in the patent |
| 17 | -36.266 | 1.6 | 1.78 / 51.9 | 16 in the patent, element 9 |
| 18 | -116.511 | 4.73 | air | 17 in the patent |
| 19 | -18.318 | 2 | 1.7725 / 49.6 | 18 in the patent, element 10 |
| 20 | -75.376 | d20 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 1.489E-05 | 3.057E-08 | 1.462E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 45 | mm | 0.18 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.22 | mm | 0.0689 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.05 | mm | 0.12 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 80 | mm | 0.32 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 62.11 | mm | 0.248 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
