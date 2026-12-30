# Zoom lens, 6 elements, 36.0953 to 191.8467 mm, f/4.16 to 11.66

- lens: US6094313A/example-4
- source: US6094313A
- example: Example 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 36.0953 to 191.8467
- f_number: 4.16 to 11.66
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 7
aspheric surfaces. The focal length is 36.0953 to 191.8467 mm at f/4.16 to 11.66. The table gives 5
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d7 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 36.0953 | 4.16 | 2.397 | 3.725 | 15.458 | 0.7206 | 6.104016 |
| 2 | 38.9446 | 4.49 | 4.106 | 3.8396 | 14.3351 | 0.77 | 8.138163 |
| 3 | 63.8 | 5.4 | 13.9912 | 4.053 | 7.7076 | 1.5085 | 25.71492 |
| 4 | 175.3739 | 10.66 | 23.2694 | 4.1211 | 0.777 | 1.7211 | 104.1294 |
| 5 | 191.8467 | 11.66 | 23.5902 | 4.1261 | 0.4209 | 1.7256 | 115.8535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.91466 | 3 | 1.603 / 65.6 | element 1, asphere |
| 2 | -32.63899 | 0.1 | air |  |
| 3 | -35.96943 | 1.85 | 1.6935 / 50.8 | element 2 |
| 4 | 134.90427 | d4 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | 17.90907 | 3 | 1.7552 / 27.5 | element 3, asphere |
| 7 | 13.84165 | d7 | air |  |
| 8 | 483.19873 | 5.304227 | 1.497 / 81.6 | element 4, asphere |
| 9 | -11.42565 | d9 | air | asphere |
| 10 | -14.69252 | 2.43 | 1.84666 / 23.8 | element 5, asphere |
| 11 | -12.69256 | d11 | air |  |
| 12 | -13.97029 | 1.65 | 1.755 / 52.8 | element 6, asphere |
| 13 | 536.05322 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.65833E-05 | -1.9462E-07 | -5.13473E-11 | 3.89547E-13 |
| 4 | 0 | -5.54226E-05 | -1.65789E-07 | 3.92617E-10 | -5.31348E-14 |
| 6 | 0 | -6.8108E-05 | -7.8752E-07 | 9.53367E-10 | -2.14046E-10 |
| 8 | 0 | -3.10912E-05 | 6.01313E-08 | 8.56866E-09 | 4.02819E-11 |
| 9 | 0 | 1.90132E-06 | 4.04817E-07 | 4.64082E-10 | 0 |
| 10 | 0 | 2.6024E-05 | -1.09329E-06 | 5.61238E-09 | -4.14424E-11 |
| 12 | 0 | -9.5524E-06 | 9.07038E-07 | -2.14588E-09 | 5.94011E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0953 | mm | 0.144 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 38.9446 | mm | 0.156 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 63.8 | mm | 0.255 | printed | Example 4 in text.md |
| f_4 | focal length | position 4 | 175.3739 | mm | 0.701 | printed | Example 4 in text.md |
| f_5 | focal length | position 5 | 191.8467 | mm | 0.767 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index 1.74062 for the last lens (surfaces 12 and 13). It must be 1.75500:
  with it all five printed focal lengths follow to 4 or 5 digits. With 1.74062 they are 0.7 to 11 %
  short. A glass with exactly this index exists (Ohara YGH51, Abbe number 52.3). The printed Abbe
  number 52.8 is kept.
- The patent prints the power of ten of A10 of surface 10 as "10^-0". A digit is lost. It is taken
  as 10^-10, as for the other surfaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
