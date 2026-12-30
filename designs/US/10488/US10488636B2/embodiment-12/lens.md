# Projection zoom lens 13 to 19.6 mm, embodiment 12

- lens: US10488636B2/embodiment-12
- source: US10488636B2
- example: Tables 45 to 47 in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens in five groups for a digital mirror projector, 15 elements. By Ricoh Company, Ltd., from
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

| position | focal length | d6 | d13 | d15 | d20 | d27 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13 | 7.4 | 10.36 | 8.16 | 1.17 | 0.3 | 32.088 | -0.0003 |
| 2 | 15.9731 | 9.78 | 3.94 | 5.34 | 1.76 | 2.97 | 35.689 | -0.0002 |
| 3 | 19.6 | 9.85 | 0.88 | 1.3 | 2.51 | 4.11 | 40.786 | 0.0004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.449 | 2.3 | 1.834 / 37.35 | element 1 |
| 2 | 26.427 | 6.56 | air |  |
| 3 | -53.376 | 4 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -109.653 | 4.05 | air | asphere |
| 5 | 92.643 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 28.232 | d6 | air |  |
| 7 | 52.587 | 7.13 | 1.74077 / 27.79 | element 4 |
| 8 | -49.285 | 0.3 | air |  |
| 9 | -115.143 | 1.5 | 1.497 / 81.55 | element 5 |
| 10 | 18.863 | 6.63 | air |  |
| 11 | -51.003 | 5.78 | 1.64769 / 33.79 | element 6 |
| 12 | -17.507 | 1.8 | 1.7725 / 49.6 | cemented, element 7 |
| 13 | -115.408 | d13 | air |  |
| 14 | 163.737 | 5.96 | 1.72 / 46.02 | element 8 |
| 15 | -100.84 | d15 | air |  |
| 16 | 30.237 | 3.55 | 1.6935 / 53.21 | element 9 |
| 17 | 79.627 | 11.09 | air |  |
| 18 | 19.188 | 4.45 | 1.497 / 81.55 | element 10 |
| 19 | -115.974 | 0.36 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 939.962 | 1.5 | 1.834 / 37.35 | element 11 |
| 22 | 11.33 | 4.78 | 1.48749 / 70.44 | cemented, element 12 |
| 23 | -102.568 | 2.71 | air |  |
| 24 | -14.396 | 1.6 | 1.8061 / 40.93 | element 13 |
| 25 | -21.083 | 0.3 | air |  |
| 26 | 150.443 | 4.13 | 1.48749 / 70.44 | element 14 |
| 27 | -20.138 | d27 | air |  |
| 28 | -42.06487 | 2.1 | 1.5168 / 64.17 | element 15, asphere |
| 29 | -38.38528 | d29 | air |  |
| 30 | infinity | 1 | 1.5168 / 64.17 | plane plate |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.2637E-05 | -1.7443E-07 | 2.6784E-10 | -4.4343E-14 | -4.7993E-16 | 8.2672E-19 | -5.3601E-22 |
| 4 | 0 | 7.7646E-05 | -8.9716E-08 | -1.6957E-10 | 7.8428E-13 | 9.5429E-16 | -6.3341E-18 | 6.0698E-21 |
| 28 | 0 | -8.2792E-06 | -3.5642E-08 | 5.8201E-10 | -7.3678E-13 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | Tables 45 to 47 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.078 | printed | Tables 45 to 47 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number 2.56 at the short end, 3.34 at the long end. Half field 42.1 degrees at the short end.
- The plane surface 20 in the table is taken as the stop. The text does not say so, but the printed
  distance of the pupil from the display (condition 11, about 4.3 times the picture height) leads
  there.
- The space in front of the cover glass is not printed (called Bf). It is calculated for the screen
  at 1600 mm, the distance of the examples.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
