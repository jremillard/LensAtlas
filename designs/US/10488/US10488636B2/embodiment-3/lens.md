# Projection zoom lens 13 to 19.6 mm, embodiment 3

- lens: US10488636B2/embodiment-3
- source: US10488636B2
- example: Tables 9 to 11 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens in five groups for a digital mirror projector, 14 elements. By Ricoh Company, Ltd., from
the patent "Projection zoom lens and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1600 from surface 1.
- Stop: surface 20.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: image heights up to 11.7.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d13 | d15 | d20 | d27 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 13 | 6.34 | 11.06 | 7.55 | 1.06 | 32.085 | -0.0001 |
| 2 | 15.971 | 9.27 | 4.06 | 4.72 | 1.77 | 38.248 | 0 |
| 3 | 19.6 | 9.38 | 0.8 | 0.8 | 2.5 | 44.507 | 0.0004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.317 | 2.3 | 1.834 / 37.3 | element 1 |
| 2 | 26.507 | 6.7 | air |  |
| 3 | -49.145 | 4 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -93.737 | 4.2 | air | asphere |
| 5 | 107.867 | 2 | 1.84666 / 23.8 | element 3 |
| 6 | 29.68 | d6 | air |  |
| 7 | 57.965 | 6.84 | 1.74077 / 27.8 | element 4 |
| 8 | -49.565 | 0.3 | air |  |
| 9 | -119.866 | 1.5 | 1.497 / 81.5 | element 5 |
| 10 | 19.136 | 6.92 | air |  |
| 11 | -41.223 | 5.43 | 1.64769 / 33.8 | element 6 |
| 12 | -16.675 | 1.8 | 1.7725 / 49.6 | cemented, element 7 |
| 13 | -77.854 | d13 | air |  |
| 14 | 93.718 | 6 | 1.72 / 46 | element 8 |
| 15 | -145.518 | d15 | air |  |
| 16 | 30.927 | 3.5 | 1.6935 / 53.2 | element 9 |
| 17 | 79.686 | 11.4 | air |  |
| 18 | 18.447 | 4.37 | 1.497 / 81.5 | element 10 |
| 19 | -190.324 | 0.39 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 195.779 | 1.5 | 1.834 / 37.3 | element 11 |
| 22 | 10.964 | 4.89 | 1.48749 / 70.4 | cemented, element 12 |
| 23 | -97.137 | 2.66 | air |  |
| 24 | -14.751 | 1.6 | 1.8061 / 40.9 | element 13 |
| 25 | -29.458 | 0.3 | air |  |
| 26 | 101.453 | 4.7 | 1.51633 / 64.1 | element 14 |
| 27 | -16.829 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.0309E-05 | -1.6071E-07 | 2.4996E-10 | -4.0536E-14 | -4.3525E-16 | 7.4081E-19 | -4.8502E-22 |
| 4 | 0 | 7.484E-05 | -7.8566E-08 | -1.51E-10 | 7.6378E-13 | 8.6766E-16 | -6.2556E-18 | 6.1093E-21 |
| 27 | 0.062282 | 2.2166E-05 | 5.3239E-08 | -1.8252E-10 | -3.1594E-13 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | Tables 9 to 11 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.078 | printed | Tables 9 to 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number 2.55 at the short end, 3.34 at the long end. Half field 42.1 degrees at the short end.
- The plane surface 20 in the table is taken as the stop. The text does not say so, but the printed
  distance of the pupil from the display (condition 11, about 4.3 times the picture height) leads
  there.
- The space in front of the cover glass is not printed (called Bf). It is calculated for the screen
  at 1600 mm, the distance of the examples.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
