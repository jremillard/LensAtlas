# Zoom lens, 9 elements, 6.28 to 16.60 mm, f/2.9 to 5.6

- lens: US7417800B2/embodiment-2
- source: US7417800B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.28 to 16.60
- f_number: 2.9 to 5.6
- half_field_deg: 31 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 9 elements and 5 aspheric
surfaces. The focal length is 6.28 to 16.60 mm at f/2.9 to 5.6, with a half field of 31 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.28 | 2.9 | 31 | 12.42 | 3.5 | 1.71 | 3.56 | 0.583244 |
| 2 | 10.20 | 4.1 | 19.6 | 7.15 | 7.7 | 5.51 | 0.84 | 0.571199 |
| 3 | 16.60 | 5.6 | 12.1 | 0.5 | 6.54 | 12.76 | 1.39 | 0.568092 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.8061 / 40.9 | element 1 |
| 2 | 7.773 | 2.02 | air | asphere |
| 3 | infinity | 6.8 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.55 | 0.7 | 1.66657 / 58.3 | element 2 |
| 6 | 10.144 | 1.41 | 1.84666 / 23.8 | element 3 |
| 7 | 21.616 | d7 | air |  |
| 8 | infinity | 0.5 | air | stop |
| 9 | 8.008 | 1.64 | 1.58375 / 63.1 | element 4, asphere |
| 10 | -39.545 | 1.16 | air | asphere |
| 11 | 5.431 | 1.57 | 1.48912 / 69.9 | element 5 |
| 12 | 10.432 | 0.6 | 1.80586 / 28.4 | element 6 |
| 13 | 3.401 | 0.2 | air |  |
| 14 | 3.592 | 1.2 | 1.56174 / 45.4 | element 7 |
| 15 | 4.983 | d15 | air |  |
| 16 | 13.062 | 1.24 | 1.61244 / 52 | element 8 |
| 17 | 40.846 | d17 | air |  |
| 18 | -15.286 | 1.81 | 1.6935 / 53.2 | element 9, asphere |
| 19 | -8.972 | d19 | air | asphere |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.51 | air |  |
| 22 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -0.00015414 | -4.178e-06 | 1.5665e-08 |
| 9 | 0 | -2.2838e-05 | 7.0463e-07 |  |
| 10 | 0 | 0.00023841 |  |  |
| 18 | 0 | -0.00079203 |  |  |
| 19 | 0 | -6.2617e-05 | -7.6557e-06 | 3.1585e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.28 | mm | 0.0251 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10.20 | mm | 0.0408 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 16.60 | mm | 0.0664 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.00878 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.0244 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0285 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A4 of surface 18 of the patent (19 here) is printed as -0.62617 x 10^-3. With it the rays at the
  edge of the picture scatter over 0.03 to 0.07 mm, with -0.62617 x 10^-4 over less than 0.01 mm at
  all three positions. The smaller value is entered.
- The patent gives the stop only in words, 0.5 in front of its surface 8. It is surface 8 here, so
  the later surfaces have a number that is higher by one than in the patent.
