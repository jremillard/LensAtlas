# Zoom lens, 7 elements, 8.119 to 23.244 mm, f/2.87 to 5.15

- lens: US7092170B2/embodiment-1
- source: US7092170B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.119 to 23.244
- f_number: 2.87 to 5.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 8.119 to 23.244 mm at f/2.87 to 5.15. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 8.119 | 2.87 | not given | 18.31 | 6.21 | 4.16 | 0.79 |
| 2 | 13.436 | 3.7 | not given | 8.63 | 12.49 | 3.76 | 0.8 |
| 3 | 23.244 | 5.15 | not given | 1.99 | 23.05 | 3.87 | 0.79 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.77377 / 47.17 | element 1 |
| 2 | 7.49 | 2.72 | air | asphere |
| 3 | 13.222 | 2.11 | 1.80518 / 25.42 | element 2 |
| 4 | 38.308 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 16.536 | 1.77 | 1.7433 / 49.33 | element 3, asphere |
| 7 | -41.171 | 0.02 | air | asphere |
| 8 | 5.596 | 2.48 | 1.51633 / 64.14 | element 4 |
| 9 | 16.03 | 1.02 | 1.80518 / 25.42 | element 5 |
| 10 | 4.623 | 1.02 | air |  |
| 11 | 1319.76 | 1.43 | 1.51633 / 64.14 | element 6 |
| 12 | -24.853 | d12 | air |  |
| 13 | 37.064 | 2.07 | 1.744 / 44.78 | element 7 |
| 14 | -36.893 | d14 | air |  |
| 15 | infinity | 0.95 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.55 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.697 | 7.6575E-06 | -1.68254E-12 | -1.42325E-15 | -8.4969E-12 |
| 6 | 9.778 | -4.32998E-04 | -5.71365E-06 | -4.7078E-08 | -6.55631E-09 |
| 7 | -29.058 | -1.46704E-04 | 1.20833E-06 | 7.61198E-08 | 2.82407E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.119 | mm | 0.0325 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 13.436 | mm | 0.0537 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 23.244 | mm | 0.093 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
