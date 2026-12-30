# Zoom lens, 8 elements, 6.002 to 14.5 mm, f/2.83 to 4.53

- lens: US7403329B2/embodiment-5
- source: US7403329B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.002 to 14.5
- f_number: 2.83 to 4.53
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic imaging apparatus". It has 8 elements
and 3 aspheric surfaces. The focal length is 6.002 to 14.5 mm at f/2.83 to 4.53. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.00205 | 2.8339 | not given | 14.54324 | 1.99997 | 5.56252 | 2.64284 |
| 2 | 9.32999 | 3.6263 | not given | 7.74846 | 7.53021 | 6.84013 | 2.62311 |
| 3 | 14.49987 | 4.5287 | not given | 1.50004 | 5.90077 | 14.70483 | 2.64285 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0621 | 1.2 | 1.8061 / 40.92 | element 1 |
| 2 | 8.3645 | 2.9 | air |  |
| 3 | infinity | 12.5 | 1.7859 / 44.2 |  |
| 4 | infinity | 0.41 | air |  |
| 5 | -31.2818 | 1 | 1.8061 / 40.92 | element 2 |
| 6 | 8.7365 | 1 | air | asphere |
| 7 | 14.3899 | 1.82 | 1.71736 / 29.52 | element 3 |
| 8 | -24.1035 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 8.7325 | 2.3 | 1.8061 / 40.92 | element 4, asphere |
| 11 | -33.283 | 0.15 | air |  |
| 12 | 15.6487 | 2.7 | 1.6935 / 53.21 | element 5 |
| 13 | -15 | 0.8 | 1.80518 / 25.42 | element 6 |
| 14 | 5.4464 | d14 | air |  |
| 15 | 16.098 | 1.6 | 1.48749 / 70.23 | element 7 |
| 16 | 189.4865 | d16 | air |  |
| 17 | 18.7236 | 1.5 | 1.6935 / 53.21 | element 8, asphere |
| 18 | infinity | 0.6 | 1.6935 / 53.21 |  |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -3.6707E-04 | 3.8769E-06 | -1.3374E-07 |
| 10 | 0 | -2.3323E-04 | -8.7577E-07 | -3.8688E-08 |
| 17 | 0 | -2.478E-04 | 1.122E-05 | -3.8744E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.00205 | mm | 0.024 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 9.32999 | mm | 0.0373 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 14.49987 | mm | 0.058 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
