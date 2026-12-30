# Zoom lens, 15 elements, 10.51 to 107.09 mm, f/2.81 to 6.07

- lens: US7907354B2/embodiment-2
- source: US7907354B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: 2.81 to 6.07
- half_field_deg: 39.62 to 4.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped with the
zoom lens and method for forming an image of an object and varying a focal length". It has 15
elements and 3 aspheric surfaces. The focal length is 10.51 to 107.09 mm at f/2.81 to 6.07, with a
half field of 39.62 to 4.32 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | 2.81 | 39.615 | 1.3 | 19.4755 | 4.2432 | 3.457 | 0.508366 |
| 2 | 26.97 | 4.15 | 16.58 | 11.6908 | 8.8546 | 2.3898 | 19.1096 | 0.517721 |
| 3 | 70 | 5.4 | 6.55 | 27.46 | 3.6639 | 1.3331 | 34.1494 | 0.533348 |
| 4 | 107.09 | 6.07 | 4.315 | 32.4547 | 1.3 | 0.8 | 41.8788 | 0.547655 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.1707 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 44.9397 | 4.51 | 1.497 / 81.54 | element 2 |
| 3 | -223.0288 | 0.5 | air |  |
| 4 | 47.2799 | 2.74 | 1.64 / 60.08 | element 3 |
| 5 | 143.0742 | d5 | air |  |
| 6 | 540.3096 | 1 | 1.80139 / 45.45 | element 4 |
| 7 | 12.1138 | 3.25 | air | asphere |
| 8 | -43.2307 | 0.85 | 1.7725 / 49.6 | element 5 |
| 9 | 24.0563 | 0.1 | air |  |
| 10 | 20.9512 | 3.29 | 1.84666 / 23.78 | element 6 |
| 11 | -27.8419 | 0.45 | air |  |
| 12 | -21.1048 | 0.85 | 1.741 / 52.64 | element 7 |
| 13 | 91.2436 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 16.2326 | 2.39 | 1.603 / 65.44 | element 8 |
| 16 | -43.8267 | 0.1 | air |  |
| 17 | 19.1663 | 2.52 | 1.497 / 81.54 | element 9 |
| 18 | -21.0122 | 1.82 | 1.883 / 40.76 | element 10 |
| 19 | 32.7971 | 1.86 | air |  |
| 20 | -9.0388 | 1 | 1.8061 / 40.73 | element 11 |
| 21 | -11.6361 | d21 | air | asphere |
| 22 | 23.639 | 2.75 | 1.61881 / 63.85 | element 12 |
| 23 | -19.2325 | 0.53 | air | asphere |
| 24 | 19.8235 | 3.32 | 1.603 / 65.44 | element 13 |
| 25 | -20.048 | 1.36 | 1.7725 / 49.6 | element 14 |
| 26 | 13.4859 | d26 | air |  |
| 27 | 37.1724 | 2.18 | 1.497 / 81.54 | element 15 |
| 28 | 275.1742 | 8.53 | air |  |
| 29 | infinity | 1 | 1.5168 / 64.12 |  |
| 30 | infinity | 1.5 | air |  |
| 31 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 32 | infinity | 0.4 | air |  |
| 33 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.559 | 2.0089E-05 | -1.0456E-08 | 1.828E-09 | -1.5326E-11 |
| 21 | -1.3038 | -1.6898E-04 | -1.3338E-06 | 4.2693E-10 | -8.0522E-11 |
| 23 | -0.938 | 1.2468E-04 | 4.1609E-07 | -9.5581E-09 | 7.335E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 26.97 | mm | 0.108 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 107.09 | mm | 0.428 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
