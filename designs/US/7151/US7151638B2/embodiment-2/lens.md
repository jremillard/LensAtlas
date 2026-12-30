# Zoom lens, 9 elements, 4.737 to 21.575 mm, f/3.56 to 5

- lens: US7151638B2/embodiment-2
- source: US7151638B2
- example: Tables 3, 3A and 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.737 to 21.575
- f_number: 3.56 to 5
- half_field_deg: 39.15 to 9.57
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming lens system and device using the zooming
lens system". It has 9 elements and 5 aspheric surfaces. The focal length is 4.737 to 21.575 mm at
f/3.56 to 5, with a half field of 39.15 to 9.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d3 | d8 | d9 | d14 | d16 | d18 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.737 | 0.6 | 7.709 | 3.108 | 2 | 3.652 | 0.7996165 | 3.56 | 39.15 |
| 2 | 10.117 | 5.225 | 4.171 | 1.2 | 8.52 | 2.578 | 0.800285 | not given | not given |
| 3 | 21.575 | 15.097 | 1.269 | 1 | 11.831 | 2.368 | 0.8003694 | 5 | 9.57 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.085 | 0.91 | 1.92286 / 18.9 | element 1 |
| 2 | 12.792 | 4.11 | 1.72047 / 34.7 | element 2 |
| 3 | 98.998 | d3 | air |  |
| 4 | 63.441 | 0.84 | 1.83481 / 42.7 | element 3, asphere |
| 5 | 4.533 | 2.09 | air |  |
| 6 | 18.494 | 2.45 | 1.76182 / 26.5 | element 4 |
| 7 | -8.13 | 0.74 | 1.83481 / 42.7 | element 5 |
| 8 | 165.705 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 8.333 | 2.85 | 1.58913 / 61.15 | element 6, asphere |
| 11 | -10.6 | 0.1 | air | asphere |
| 12 | 13 | 2.42 | 1.83481 / 42.7 | element 7 |
| 13 | -4.942 | 0.8 | 1.69895 / 30.1 | element 8 |
| 14 | 4.527 | d14 | air |  |
| 15 | 12.5 | 1.86 | 1.58913 / 61.15 | element 9, asphere |
| 16 | -46.232 | d16 | air |  |
| 17 | infinity | 0.9 | 1.5168 / 64.2 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.98102E-04 | -3.68668E-06 | 4.52405E-08 | -2.67683E-10 |
| 8 | 0 | -4.56912E-04 | -2.43635E-06 | -7.31048E-07 | -1.13163E-08 |
| 10 | 0 | -7.28261E-04 | 5.77887E-06 | 1.03208E-06 | -1.81386E-07 |
| 11 | 0 | 4.65357E-04 | 1.34799E-05 | -4.37956E-07 | 6.85503E-08 |
| 15 | 0 | -6.8055E-05 | 1.42409E-05 | -6.37766E-07 | 1.29041E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.737 | mm | 0.0189 | printed | Tables 3, 3A and 4 in text.md |
| f_2 | focal length | position 2 | 10.117 | mm | 0.0405 | printed | Tables 3, 3A and 4 in text.md |
| f_3 | focal length | position 3 | 21.575 | mm | 0.0863 | printed | Tables 3, 3A and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
