# Zoom lens, 10 elements, 39.3 to 130.01 mm, f/3.8 to 9.6

- lens: US5838500A/embodiment-3
- source: US5838500A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 130.01
- f_number: 3.8 to 9.6
- half_field_deg: 28.2 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High-powered zoom lens system".
It has 10 elements and 2 aspheric surfaces. The focal length is 39.3 to 130.01 mm at f/3.8 to 9.6,
with a half field of 28.2 to 9.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 3.8 | 28.2 | 2.79 | 14.31 | 9.781554 |
| 2 | 70.02 | 5.8 | 16.7 | 10.96 | 7.17 | 30.309534 |
| 3 | 130.01 | 9.6 | 9.3 | 16.56 | 2.11 | 69.394766 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.092 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | -48.183 | 0.1 | air |  |
| 3 | 39.535 | 3.36 | 1.48749 / 70.2 | element 2 |
| 4 | -54.3 | d4 | air |  |
| 5 | -16.595 | 1.4 | 1.734 / 51.5 | element 3 |
| 6 | 17.771 | 3.32 | 1.80518 / 25.4 | element 4 |
| 7 | 38.661 | 0.2 | air |  |
| 8 | 20.673 | 1.4 | 1.69895 / 30.1 | element 5 |
| 9 | 11.18 | 3.54 | 1.62041 / 60.3 | element 6 |
| 10 | -96.648 | 0.2 | air |  |
| 11 | 46.11 | 2.93 | 1.58913 / 61.2 | element 7 |
| 12 | -18.501 | 0.92 | air | asphere |
| 13 | infinity | d13 | air | stop in the patent, stop |
| 14 | -86.818 | 2.82 | 1.58547 / 29.9 | 13 in the patent, element 8, asphere |
| 15 | -27.35 | 3.44 | air | 14 in the patent |
| 16 | -12.308 | 1.5 | 1.7725 / 49.6 | 15 in the patent, element 9 |
| 17 | 150.518 | 2 | 1.80518 / 25.4 | 16 in the patent, element 10 |
| 18 | -1129.128 | d18 | air | 17 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.8708E-05 | 1.11792E-07 | -1.5982E-09 | 0 |
| 14 | 0 | 5.4323E-05 | 3.0075E-08 | 1.2396E-09 | 3.8473E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.79 | mm | 0.0392 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 70.02 | mm | 0.28 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.31 | mm | 0.121 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 130.01 | mm | 0.52 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.41 | mm | 0.278 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
