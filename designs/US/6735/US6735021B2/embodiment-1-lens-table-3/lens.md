# Zoom lens, 7 elements, 39 to 130 mm, f/5.6 to 12.8

- lens: US6735021B2/embodiment-1-lens-table-3
- source: US6735021B2
- example: Embodiment 1 lens table 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 130
- f_number: 5.6 to 12.8
- half_field_deg: 28.4 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system and a focusing method thereof".
It has 7 elements and 3 aspheric surfaces. The focal length is 39 to 130 mm at f/5.6 to 12.8, with a
half field of 28.4 to 9.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39 | 5.6 | 28.4 | 2.72 | 13.33 | 8.400951 |
| 2 | 60 | 8 | 20 | 6.71 | 7.66 | 23.829693 |
| 3 | 130 | 12.8 | 9.5 | 9.66 | 1.69 | 76.180579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.641 | 2.27 | 1.48 / 71.5 | element 1 |
| 2 | 34.215 | 1.67 | air |  |
| 3 | -13.11 | 1.8 | 1.847 / 37.4 | element 2, asphere |
| 4 | -55.63 | 0.6 | air |  |
| 5 | -91.778 | 2.4 | 1.53851 / 47.3 | element 3 |
| 6 | -12.532 | d6 | air |  |
| 7 | 24.484 | 3.16 | 1.49431 / 60.9 | element 4 |
| 8 | -11.935 | 1.4 | 1.804 / 46.6 | element 5 |
| 9 | -25.261 | 1 | air |  |
| 10 | infinity | d10 | air | stop in the patent, stop |
| 11 | -71.308 | 2.53 | 1.58547 / 29.9 | 10 in the patent, element 6, asphere |
| 12 | -28.102 | 4 | air | 11 in the patent, asphere |
| 13 | -10.473 | 1.5 | 1.76541 / 52.3 | 12 in the patent, element 7 |
| 14 | -59.959 | d14 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.637E-06 | -1.366E-07 | 0 |
| 11 | 0 | -2.704E-05 | 1.289E-06 | -3.353E-09 |
| 12 | 0 | -1.052E-04 | 1.053E-06 | -5.925E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.4 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.84 | mm | 0.0954 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| f_3 | focal length | position 3 | 130 | mm | 0.52 | printed | lens table of Embodiment 1 lens table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.07 | mm | 0.304 | printed | lens table of Embodiment 1 lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
