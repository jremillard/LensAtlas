# Zoom lens, 16 elements, 28.8 to 194.04 mm, f/3.42 to 5.88

- lens: US5694253A/embodiment-2
- source: US5694253A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 194.04
- f_number: 3.42 to 5.88
- half_field_deg: 38.24 to 6.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High zoom ratio zoom lens". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194.04 mm at f/3.42 to 5.88, with a half field of
38.24 to 6.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.42 | 38.245 | 2.05 | 20.59 | 6.3 | 39.087804 |
| 2 | 70.02 | 4.72 | 16.58 | 19.66 | 10.93 | 2.69 | 61.393164 |
| 3 | 194.04 | 5.88 | 6.125 | 38.66 | 1.8 | 1.12 | 80.45831 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.1202 | 2 | 1.80458 / 25.5 | element 1 |
| 2 | 45.3047 | 7.9 | 1.65844 / 50.8 | element 2 |
| 3 | 292.339 | 0.1 | air |  |
| 4 | 56.1115 | 5.1 | 1.7335 / 51.1 | element 3 |
| 5 | 302.527 | d5 | air |  |
| 6 | 101.7605 | 1.5 | 1.84042 / 43.4 | element 4, asphere |
| 7 | 17.2357 | 5.5 | air |  |
| 8 | -46.3899 | 1.2 | 1.79668 / 45.44 | element 5 |
| 9 | 76.8704 | 0.1 | air |  |
| 10 | 31.7453 | 4.6 | 1.74077 / 27.6 | element 6 |
| 11 | -39.1956 | 1 | air |  |
| 12 | -22.6074 | 1.2 | 1.79668 / 45.4 | element 7 |
| 13 | 36.4138 | 2.5 | 1.86074 / 23 | element 8 |
| 14 | 488.1784 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 32.1384 | 3.5 | 1.65844 / 50.8 | element 9 |
| 17 | -88.1565 | 0.1 | air |  |
| 18 | 46.5535 | 2.8 | 1.65844 / 50.8 | element 10 |
| 19 | -259.3912 | 1.25 | air |  |
| 20 | -37.5471 | 1.2 | 1.86074 / 23 | element 11 |
| 21 | 461.1561 | d21 | air |  |
| 22 | 32.5992 | 4.6 | 1.51835 / 60.2 | element 12, asphere |
| 23 | -35.5563 | 2.5 | air |  |
| 24 | 80.31 | 1.5 | 1.80384 / 33.9 | element 13 |
| 25 | 23.2292 | 1.9 | air |  |
| 26 | 174.5852 | 2.8 | 1.66755 / 42 | element 14 |
| 27 | -51.0425 | 0.1 | air |  |
| 28 | 62.1005 | 6.1 | 1.57501 / 41.4 | element 15 |
| 29 | -17 | 1.2 | 1.79668 / 45.4 | element 16 |
| 30 | 105.4175 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 27.8 | 2.5569E-06 | 6.5972E-09 | -3.0515E-11 | 2.3865E-13 |
| 22 | 0 | -1.9378E-05 | 3.2953E-09 | -1.6278E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70.02 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 194.04 | mm | 0.776 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
