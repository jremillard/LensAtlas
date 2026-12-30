# Zoom lens, 18 elements, 35.04 to 350.37 mm, f/3.5 to 5.6

- lens: US10761302B2/embodiment-2
- source: US10761302B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.04 to 350.37
- f_number: 3.5 to 5.6
- half_field_deg: 30.36 to 3.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 3 aspheric surfaces. The focal length is 35.04 to 350.37 mm at f/3.5 to 5.6, with a
half field of 30.36 to 3.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d24 | d27 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 35.04 | 3.5 | 30.36 | 3.4 | 90.17 | 32.03 | 5.26 | 24.02 | 40.134405 |
| 2 | 152.85 | 4.97 | 8.05 | 67.03 | 26.54 | 11.41 | 12.62 | 37.28 | 40.123387 |
| 3 | 350.37 | 5.6 | 3.53 | 94.3 | -0.73 | 5.78 | 13 | 42.53 | 40.158166 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 231.052 | 4.82 | 1.9165 / 31.6 | element 1 |
| 2 | 107.148 | 11.4 | 1.497 / 81.5 | element 2 |
| 3 | 3964.23 | 0.44 | air |  |
| 4 | 106.358 | 8.16 | 1.59522 / 67.7 | element 3 |
| 5 | 332.956 | 0.44 | air |  |
| 6 | 172.269 | 4.74 | 1.76385 / 48.5 | element 4 |
| 7 | 351.01 | d7 | air |  |
| 8 | 743.763 | 2.92 | 1.85135 / 40.1 | element 5 |
| 9 | 30.819 | 15.14 | air | asphere |
| 10 | -68.206 | 2.04 | 1.76385 / 48.5 | element 6 |
| 11 | 174.625 | 0.44 | air |  |
| 12 | 86.955 | 9.28 | 1.85478 / 24.8 | element 7 |
| 13 | -90.104 | 3.34 | air |  |
| 14 | -57.558 | 2.04 | 1.59522 / 67.7 | element 8 |
| 15 | -118.238 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 30.268 | 9.04 | 1.85135 / 40.1 | element 9, asphere |
| 18 | 257.283 | 1.41 | air | asphere |
| 19 | 68.898 | 2.58 | 2.001 / 29.1 | element 10 |
| 20 | 20.436 | 10.01 | 1.43875 / 94.9 | element 11 |
| 21 | -103.013 | 2.82 | air |  |
| 22 | 109.505 | 4.22 | 1.59522 / 67.7 | element 12 |
| 23 | -82.918 | 1.75 | 2.001 / 29.1 | element 13 |
| 24 | -117.731 | d24 | air |  |
| 25 | -308.251 | 4.79 | 1.95906 / 17.5 | element 14 |
| 26 | -36.208 | 1.75 | 1.85135 / 40.1 | element 15 |
| 27 | 29.84 | d27 | air |  |
| 28 | -85.853 | 10.47 | 1.48749 / 70.2 | element 16 |
| 29 | -30.172 | 2.19 | 2.00069 / 25.5 | element 17 |
| 30 | -52.685 | 0.32 | air |  |
| 31 | 561.918 | 9.64 | 1.48749 / 70.2 | element 18 |
| 32 | -45.048 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | -0.858884 | 2.44009E-06 | 1.3647E-09 | 1.12686E-12 | 0 | 0 |
| 17 | -0.101514 | -6.32569E-07 | 5.54329E-10 | -1.93658E-13 | 9.12265E-16 | 7.72177E-19 |
| 18 | -94.0298 | 3.26479E-06 | 2.1808E-10 | -3.31254E-12 | 9.74931E-15 | -9.91021E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.04 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.1 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 152.85 | mm | 0.611 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.1 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 350.37 | mm | 1.4 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.1 | mm | 0.175 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
