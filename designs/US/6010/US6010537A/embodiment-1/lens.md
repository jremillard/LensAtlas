# Zoom lens, 14 elements, 22.5 to 214.92 mm, f/4.6 to 7.69

- lens: US6010537A/embodiment-1
- source: US6010537A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 214.92
- f_number: 4.6 to 7.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having an image blur compensation
function". It has 14 elements and 5 aspheric surfaces. The focal length is 22.5 to 214.92 mm at
f/4.6 to 7.69. The table gives 3 positions.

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
- Field: image heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d27 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.6 | not given | 0.685 | 14.541 | 5.2 | 3.678 | 17.999504 | 17.9995 |
| 2 | 69.99 | 6.2 | not given | 20.425 | 6.992 | 2.775 | 2.065 | 39.835542 | 39.83554 |
| 3 | 214.92 | 7.69 | not given | 34.113 | 0.64 | 2.3 | 1 | 69.042643 | 69.04264 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.911 | 0.96 | 1.83350 / 21.00 | element 1 |
| 2 | 46.992 | 7.455 | 1.49310 / 83.58 | element 2 |
| 3 | -1095.638 | 0.1 | air |  |
| 4 | 37.5 | 4.594 | 1.49310 / 83.58 | element 3 |
| 5 | 74.197 | d5 | air |  |
| 6 | 37.598 | 0.96 | 1.77250 / 49.77 | element 4, asphere |
| 7 | 12.53 | 5.895 | air |  |
| 8 | -31.071 | 0.96 | 1.77250 / 49.77 | element 5 |
| 9 | 123.107 | 0.1 | air |  |
| 10 | 24.579 | 2.304 | 1.83350 / 21.00 | element 6 |
| 11 | -116.103 | 2.03 | air |  |
| 12 | -18.519 | 0.96 | 1.75450 / 51.57 | element 7 |
| 13 | 219.304 | d13 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 14.486 | 3.42 | 1.49310 / 83.58 | element 8 |
| 16 | -52.186 | 0.1 | air |  |
| 17 | 11.999 | 2.255 | 1.49310 / 83.58 | element 9 |
| 18 | 29.718 | 1.636 | air |  |
| 19 | 66.111 | 1.912 | 1.83400 / 37.05 | element 10, asphere |
| 20 | 16.132 | d20 | air | asphere |
| 21 | 25.231 | 2.955 | 1.48749 / 70.44 | element 11 |
| 22 | -18.088 | 2 | 1.83350 / 21.00 | element 12 |
| 23 | -32.687 | d23 | air |  |
| 24 | -64.281 | 2.804 | 1.84666 / 23.82 | element 13, asphere |
| 25 | -23.387 | 3.437 | air | asphere |
| 26 | -15.978 | 0.96 | 1.75450 / 51.57 | element 14 |
| 27 | -124.076 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 8.36453E-06 | 6.73531E-08 | -1.05661E-09 | 5.12762E-12 | 8.8135E-16 |
| 19 | 0 | -3.99859E-05 | 2.1782E-07 | 9.5114E-10 | -2.03856E-11 | -2.99746E-13 |
| 20 | 0 | 7.72246E-05 | 7.21832E-07 | 5.10686E-09 | 4.23894E-11 | -7.30888E-13 |
| 24 | 0 | -4.56529E-05 | -5.15301E-07 | -5.28456E-09 | 4.14593E-11 | -7.13542E-13 |
| 25 | 0 | -3.44389E-05 | -5.29349E-07 | 5.01134E-10 | -4.32657E-11 | -2.00279E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 69.99 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 214.92 | mm | 0.86 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the plots of the lateral aberrations go up to this height.
