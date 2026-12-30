# Projection zoom lens 13 to 19.6 mm, embodiment 7

- lens: US10488636B2/embodiment-7
- source: US10488636B2
- example: Tables 25 to 27 in text.md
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
| 1 | 13 | 10.27 | 9 | 7.92 | 1.53 | 32.088 | 0 |
| 2 | 15.9637 | 11.96 | 3.68 | 4.57 | 3.06 | 37.51 | -0.0005 |
| 3 | 19.6 | 11.49 | 0.8 | 0.8 | 4.65 | 42.907 | 0.0004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.492 | 2.3 | 1.90366 / 31.3 | element 1 |
| 2 | 26.233 | 6.5 | air |  |
| 3 | -67.458 | 4 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -187.393 | 3 | air | asphere |
| 5 | 54.685 | 2 | 1.92286 / 20.9 | element 3 |
| 6 | 28.402 | d6 | air |  |
| 7 | 62.981 | 7.23 | 1.74077 / 27.8 | element 4 |
| 8 | -48.178 | 0.3 | air |  |
| 9 | 500 | 1.5 | 1.497 / 81.5 | element 5 |
| 10 | 16.74 | 7.19 | air |  |
| 11 | -49.641 | 5.59 | 1.64769 / 33.8 | element 6 |
| 12 | -16.24 | 1.8 | 1.7725 / 49.6 | cemented, element 7 |
| 13 | -672.705 | d13 | air |  |
| 14 | 72.632 | 4.94 | 1.72 / 46 | element 8 |
| 15 | -62.077 | d15 | air |  |
| 16 | 25.305 | 3.22 | 1.6968 / 55.5 | element 9 |
| 17 | 41.551 | 10.16 | air |  |
| 18 | 24.98 | 3.89 | 1.497 / 81.5 | element 10 |
| 19 | -76.791 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | -77.93 | 1.5 | 1.8061 / 33.3 | element 11 |
| 22 | 12.959 | 4.72 | 1.48749 / 70.4 | cemented, element 12 |
| 23 | -43.39 | 2.27 | air |  |
| 24 | -15.48 | 1.6 | 1.8061 / 40.9 | element 13 |
| 25 | -23.073 | 0.3 | air |  |
| 26 | 90.115 | 4.45 | 1.51633 / 64.1 | element 14 |
| 27 | -20.913 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.6234E-05 | -1.5415E-07 | 2.5366E-10 | -8.4776E-14 | -4.8871E-16 | 8.76E-19 | -7.4076E-22 |
| 4 | 0 | 7.4068E-05 | -8.5135E-08 | -1.0818E-10 | 7.2425E-13 | 4.4639E-16 | -7.1712E-18 | 8.5656E-21 |
| 27 | 0.393934714 | 1.5354E-05 | 3.8223E-08 | -3.4304E-10 | 1.0072E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | Tables 25 to 27 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.078 | printed | Tables 25 to 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number 2.58 at the short end, 3.24 at the long end. Half field 42.1 degrees at the short end.
- The plane surface 20 in the table is taken as the stop. The text does not say so, but the printed
  distance of the pupil from the display (condition 11, about 4.3 times the picture height) leads
  there.
- The space in front of the cover glass is not printed (called Bf). It is calculated for the screen
  at 1600 mm, the distance of the examples.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
