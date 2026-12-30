# Zoom lens, 15 elements, 29 to 68 mm, f/2.8

- lens: US5568323A/embodiment-2
- source: US5568323A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 68
- f_number: 2.8
- half_field_deg: 37.8 to 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements
and 2 aspheric surfaces. The focal length is 29 to 68 mm at f/2.8, with a half field of 37.8 to 17.3
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 2.8 | 37.8 | 48.1 | 2.53 | 15.74 | 38.735412 |
| 2 | 50 | 2.8 | 23.2 | 13.45 | 14 | 8.7 | 45.772998 |
| 3 | 68 | 2.8 | 17.3 | 1.5 | 23.63 | 3.09 | 51.38745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 205.777 | 2 | 1.7859 / 44.2 | element 1 |
| 2 | 32.445 | 0.13 | 1.5201 / 50.8 | element 2 |
| 3 | 28.555 | 10.44 | air | asphere |
| 4 | -303.554 | 2 | 1.7725 / 49.6 | element 3 |
| 5 | 82.015 | 0.2 | air |  |
| 6 | 58.493 | 6.01 | 1.84666 / 23.9 | element 4 |
| 7 | 898.697 | d7 | air |  |
| 8 | 42.73 | 4.75 | 1.5924 / 68.3 | element 5 |
| 9 | 180.989 | 2.08 | air |  |
| 10 | 858.995 | 1.7 | 1.84666 / 23.9 | element 6 |
| 11 | 51.095 | 6.4 | 1.48749 / 70.2 | element 7 |
| 12 | -100.47 | 0.1 | air |  |
| 13 | 45.297 | 0.1 | 1.5201 / 50.8 | element 8, asphere |
| 14 | 45.297 | 6.86 | 1.6968 / 55.5 | element 9 |
| 15 | -964.373 | d15 | air |  |
| 16 | infinity | 1.39 | air | stop in the patent, stop |
| 17 | 1303.927 | 3.56 | 1.80518 / 25.4 | 16 in the patent, element 10 |
| 18 | -56.499 | 1.5 | 1.55963 / 61.2 | 17 in the patent, element 11 |
| 19 | 56.499 | 3.68 | air | 18 in the patent |
| 20 | -43.761 | 1.8 | 1.55963 | 19 in the patent, element 12 |
| 21 | 2067.812 | d21 | air | 20 in the patent |
| 22 | -267.321 | 4.8 | 1.5924 / 68.3 | 21 in the patent, element 13 |
| 23 | -29.739 | 0.1 | air | 22 in the patent |
| 24 | 60.415 | 4.6 | 1.5924 / 68.3 | 23 in the patent, element 14 |
| 25 | -89.154 | 2.09 | air | 24 in the patent |
| 26 | -32.189 | 1.6 | 1.80518 / 25.4 | 25 in the patent, element 15 |
| 27 | -156.925 | d27 | air | 26 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.8313E-06 | -5.6731E-09 | 4.8649E-12 | -1.168E-14 |
| 13 | 0 | -3.0059E-06 | -2.5869E-09 | 1.3157E-12 | -5.6482E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.74 | mm | 0.155 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
