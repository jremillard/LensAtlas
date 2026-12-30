# Zoom lens, 7 elements, 29.04 to 96.6 mm, f/5.8 to 10.8

- lens: US6701072B2/embodiment-7
- source: US6701072B2
- example: Numerical Data 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.04 to 96.6
- f_number: 5.8 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Three-lens-unit zoom optical system". It has 7
elements and 3 aspheric surfaces. The focal length is 29.04 to 96.6 mm at f/5.8 to 10.8. The table
gives 3 positions.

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

| position | focal length | F-number | d4 | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 29.04 | 5.8 | 4.51 | 10.44 | 6.637258 |
| 2 | 55.08 | 8.3 | 9.89 | 5.22 | 24.80426 |
| 3 | 96.6 | 10.8 | 16.48 | 2.06 | 49.14523 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.2811 | 1.6867 | 1.84666 / 23.78 | element 1 |
| 2 | -43.9546 | 0.2322 | air |  |
| 3 | 29.6705 | 2.8165 | 1.51633 / 64.14 | element 2 |
| 4 | -46.584 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | -11.4783 | 2.6597 | 1.741 / 52.64 | element 3 |
| 7 | -197.8995 | 0.1948 | air |  |
| 8 | 26.4936 | 2.968 | 1.51823 / 58.9 | element 4 |
| 9 | -18.6119 | 0.2648 | air |  |
| 10 | -563.9304 | 2.6895 | 1.58313 / 59.46 | element 5, asphere |
| 11 | -13.6507 | d11 | air |  |
| 12 | -23.7375 | 2.5 | 1.52542 / 55.78 | element 6, asphere |
| 13 | -22.5767 | 3.0176 | air | asphere |
| 14 | -11.5482 | 1.6 | 1.7859 / 44.2 | element 7 |
| 15 | -140.251 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -1.2112E-04 | -1.0389E-06 | 5.3158E-08 | -9.8418E-10 |
| 12 | 0 | 9.6543E-05 | 2.0172E-07 | -1.1396E-09 | 2.1057E-11 |
| 13 | 0 | 1.4209E-05 | -1.2014E-07 | 3.8122E-10 | -7.5176E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.04 | mm | 0.116 | printed | Numerical Data 7 in text.md |
| f_2 | focal length | position 2 | 55.08 | mm | 0.22 | printed | Numerical Data 7 in text.md |
| f_3 | focal length | position 3 | 96.6 | mm | 0.386 | printed | Numerical Data 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
