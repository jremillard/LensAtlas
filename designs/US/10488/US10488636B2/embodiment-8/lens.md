# Projection zoom lens 14.2 to 21.1 mm, embodiment 8

- lens: US10488636B2/embodiment-8
- source: US10488636B2
- example: Tables 29 to 31 in text.md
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
| 1 | 14.2 | 6.49 | 9.97 | 8.35 | 0.86 | 32.098 | -0.0001 |
| 2 | 17.3197 | 8.61 | 3.78 | 5.82 | 1.39 | 38.097 | -0.0003 |
| 3 | 21.1 | 8.85 | 0.8 | 1.68 | 1.93 | 44.375 | -0.0002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.39 | 2 | 1.7552 / 27.53 | element 1 |
| 2 | 27.971 | 6.92 | air |  |
| 3 | -37.277 | 4.1 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -59.504 | 5.64 | air | asphere |
| 5 | 4914.482 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 29.546 | d6 | air |  |
| 7 | 56.614 | 7.68 | 1.74077 / 27.79 | element 4 |
| 8 | -40.382 | 1.27 | air |  |
| 9 | -46.097 | 1.5 | 1.497 / 81.55 | element 5 |
| 10 | 22.058 | 5.99 | air |  |
| 11 | -57.021 | 6 | 1.64769 / 33.79 | element 6 |
| 12 | -17.121 | 1.8 | 1.7725 / 49.6 | cemented, element 7 |
| 13 | -94.921 | d13 | air |  |
| 14 | 90.549 | 6 | 1.72 / 46.02 | element 8 |
| 15 | -155.491 | d15 | air |  |
| 16 | 31.526 | 3.71 | 1.713 / 53.94 | element 9 |
| 17 | 78.606 | 10.5 | air |  |
| 18 | 17.642 | 4.96 | 1.497 / 81.55 | element 10 |
| 19 | -303.512 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 96.837 | 1.5 | 1.834 / 37.35 | element 11 |
| 22 | 10.749 | 5.04 | 1.48749 / 70.44 | cemented, element 12 |
| 23 | -226.938 | 2.79 | air |  |
| 24 | -15.477 | 1.6 | 1.8061 / 40.93 | element 13 |
| 25 | -34.192 | 0.3 | air |  |
| 26 | 70.532 | 4.72 | 1.48749 / 70.44 | element 14, asphere |
| 27 | -17.501 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.4159E-05 | -1.6258E-07 | 2.396E-10 | 1.0252E-15 | -4.4487E-16 | 5.6651E-19 | -1.4016E-22 |
| 4 | 0 | 7.777E-05 | -7.6149E-08 | -1.2751E-10 | 6.9122E-13 | 8.7161E-16 | -5.2808E-18 | 5.9419E-21 |
| 26 | 0 | -2.7356E-06 | 6.8176E-08 | 1.1402E-10 | 4.3531E-12 | 0 | 0 | 0 |
| 27 | 0 | 2.2269E-05 | 1.2531E-07 | -7.9451E-10 | 1.0073E-11 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.2 | mm | 0.057 | printed | Tables 29 to 31 in text.md |
| f_3 | focal length | position 3 | 21.1 | mm | 0.084 | printed | Tables 29 to 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Embodiment 16 repeats this lens.
- F-number 2.55 at the short end, 3.34 at the long end. Half field 39.6 degrees at the short end.
- The plane surface 20 in the table is taken as the stop. The text does not say so, but the printed
  distance of the pupil from the display (condition 11, about 4.3 times the picture height) leads
  there.
- The space in front of the cover glass is not printed (called Bf). It is calculated for the screen
  at 1600 mm, the distance of the examples.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
