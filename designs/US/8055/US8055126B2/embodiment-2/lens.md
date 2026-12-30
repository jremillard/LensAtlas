# Zoom lens, 11 elements, 6.5 to 24 mm, f/3.6 to 4.67

- lens: US8055126B2/embodiment-2
- source: US8055126B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 24
- f_number: 3.6 to 4.67
- half_field_deg: 31.98 to 8.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens, image capture apparatus, and method for
controlling zoom lens". It has 11 elements and 6 aspheric surfaces. The focal length is 6.5 to 24 mm
at f/3.6 to 4.67, with a half field of 31.98 to 8.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.6 | 31.98 | 0.4 | 6.717 | 7.298 | 2.243 | 1.99672 |
| 2 | 12.32 | 3.93 | 17.03 | 4.058 | 3.059 | 4.239 | 5.302 | 2.007561 |
| 3 | 24 | 4.67 | 8.87 | 6.717 | 0.4 | 0.978 | 8.563 | 1.978988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.325 | 0.6 | 1.92286 / 20.9 | element 1 |
| 2 | 9.4077 | 1.8 | air |  |
| 3 | infinity | 7.8 | 1.90366 / 31.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.2587 | 2.167 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -17.0405 | d6 | air | asphere |
| 7 | -50 | 0.65 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 5.84 | 0.808 | air | asphere |
| 9 | -27.134 | 0.4 | 1.7859 / 43.9 | element 4 |
| 10 | 6.5131 | 1.362 | 1.92286 / 20.9 | element 5 |
| 11 | 31.0498 | d11 | air |  |
| 12 | 12.1459 | 1.3 | 1.6935 / 53.2 | element 6, asphere |
| 13 | -38.2878 | 0.2 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | infinity | d15 | air |  |
| 16 | 13.8816 | 2.5 | 1.58313 / 59.5 | element 7, asphere |
| 17 | -5.6425 | 0.4 | 1.90366 / 31.3 | element 8 |
| 18 | -9.9494 | d18 | air |  |
| 19 | 11.5986 | 0.4 | 2.00069 / 25.5 | element 9 |
| 20 | 5.879 | 1.7 | air |  |
| 21 | 7.7715 | 1.657 | 1.48749 / 70.4 | element 10 |
| 22 | infinity | 0.5 | air |  |
| 23 | -141.5348 | 0.4 | 1.6935 / 53.3 | element 11 |
| 24 | 76.9597 | 7.199 | air |  |
| 25 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.81366E-06 | -2.08227E-06 | 1.38822E-08 | -2.65413E-09 |
| 6 | 0 | 1.42857E-04 | -3.94657E-06 | 7.85488E-08 | -3.16922E-09 |
| 7 | 0 | -3.38605E-03 | 4.44523E-04 | -2.98464E-05 | 8.20574E-07 |
| 8 | 0 | -4.45633E-03 | 5.00197E-04 | -3.29147E-05 | 7.72672E-07 |
| 12 | 0 | -2.28359E-04 | -2.61774E-06 | 8.22831E-07 | -5.0704E-08 |
| 16 | 0 | -9.12436E-05 | 2.89737E-06 | 1.52536E-07 | -1.33221E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 12.32 | mm | 0.0493 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
