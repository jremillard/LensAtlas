# Compact wide zoom lens for a digital camera, 5.97-16.9 mm, f/2.62, embodiment 7

- lens: US6839185B2/embodiment-7
- source: US6839185B2
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.62 to 4.59
- half_field_deg: 39.21 to 15.53
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens system and digital camera
using the compact zoom lens system". It has 10 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.88 mm at f/2.62 to 4.59, with a half field of 39.21 to 15.53 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.62 | 39.21 | 18.324 | 4.233 | 3.711 | 1.000721 |
| 2 | 10.04 | not given | not given | 8.565 | 10.511 | 2.702 | 1.000711 |
| 3 | 16.88 | 4.59 | 15.53 | 1.87 | 18.688 | 2.872 | 0.9999708 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.532 | 1.2 | 1.7725 / 49.62 | element 1 |
| 2 | 10.209 | 1.09 | air |  |
| 3 | 14.6 | 1.2 | 1.8061 / 40.74 | element 2 |
| 4 | 7.065 | 3.78 | air | asphere |
| 5 | 14.523 | 3.36 | 1.72825 / 28.32 | element 3 |
| 6 | -44.901 | 1 | 1.834 / 37.34 | element 4 |
| 7 | 81.338 | d7 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 9.194 | 1.88 | 1.7725 / 49.62 | element 5, asphere |
| 10 | 93.845 | 1.06 | air |  |
| 11 | 10.47 | 1.92 | 1.84666 / 23.78 | element 6 |
| 12 | 4.363 | 2.43 | 1.62041 / 60.34 | element 7 |
| 13 | 6.058 | 0.56 | air |  |
| 14 | 26.925 | 1.49 | 1.48749 / 70.44 | element 8 |
| 15 | -30.209 | d15 | air | asphere |
| 16 | 21.154 | 2.17 | 1.5168 / 64.2 | element 9, asphere |
| 17 | -34.512 | d17 | air |  |
| 18 | infinity | 1.43 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.07826E-04 | -4.85834E-06 | 4.79994E-08 | -5.13369E-09 | 1.31874E-10 | -4.44648E-12 | 1.00002E-13 | -1.19017E-15 |
| 9 | 0 | -1.10644E-04 | 2.90173E-07 | -1.07103E-07 | 2.85402E-09 | 0 | 0 | 0 | 0 |
| 15 | 0 | 9.10913E-05 | 3.24177E-07 | -1.34026E-07 | -3.59634E-08 | 0 | 0 | 0 | 0 |
| 16 | 0 | -2.67179E-05 | 5.31764E-06 | -2.07797E-07 | 3.28298E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- Lost minus sign: `A14` of surface 4 is printed as 4.44648e-12. With the minus sign, as in most
  other embodiments, the spot of light at 0.7 of the field is 8 instead of 127 micrometers wide at
  the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.
