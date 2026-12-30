# Projection zoom lens 12.4 to 18.5 mm, embodiment 10

- lens: US10488636B2/embodiment-10
- source: US10488636B2
- example: Tables 37 to 39 in text.md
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
| 1 | 12.4 | 7.9 | 10.19 | 6.98 | 1.12 | 32.099 | -0.0002 |
| 2 | 15.2051 | 9.53 | 4.66 | 4.49 | 1.91 | 37.65 | -0.0005 |
| 3 | 18.5 | 9.55 | 1.76 | 0.8 | 2.74 | 43.357 | 0.0001 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.661 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 26.441 | 7.11 | air |  |
| 3 | -42.815 | 4 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -73.861 | 3.28 | air | asphere |
| 5 | 82.087 | 2 | 1.92286 / 20.88 | element 3 |
| 6 | 27.439 | d6 | air |  |
| 7 | 50.904 | 7.05 | 1.74077 / 27.79 | element 4 |
| 8 | -49.701 | 0.3 | air |  |
| 9 | -170.144 | 1.5 | 1.497 / 81.55 | element 5 |
| 10 | 17.939 | 6.31 | air |  |
| 11 | -55.923 | 5.66 | 1.64769 / 33.79 | element 6 |
| 12 | -15.786 | 1.8 | 1.7725 / 49.6 | cemented, element 7 |
| 13 | -207.884 | d13 | air |  |
| 14 | 64.599 | 4.88 | 1.72 / 46.02 | element 8 |
| 15 | -147.036 | d15 | air |  |
| 16 | 30.23 | 3.19 | 1.6935 / 53.21 | element 9 |
| 17 | 69.717 | 9.82 | air |  |
| 18 | 18.812 | 4.09 | 1.497 / 81.55 | element 10 |
| 19 | -156.901 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 335.907 | 1.5 | 1.834 / 37.35 | element 11 |
| 22 | 10.976 | 4.44 | 1.48749 / 70.44 | cemented, element 12 |
| 23 | -269.004 | 2.71 | air |  |
| 24 | -13.961 | 1.6 | 1.8061 / 40.93 | element 13 |
| 25 | -21.675 | 0.3 | air |  |
| 26 | 78.896 | 4.41 | 1.497 / 81.61 | element 14, asphere |
| 27 | -17.491 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.17 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.5374E-05 | -1.634E-07 | 2.4362E-10 | -2.3225E-14 | -4.7486E-16 | 6.2305E-19 | -2.8932E-22 |
| 4 | 0 | 7.8094E-05 | -7.5457E-08 | -1.4355E-10 | 6.7055E-13 | 6.1644E-16 | -5.9963E-18 | 6.7931E-21 |
| 26 | 0 | -2.5032E-06 | -2.7651E-08 | 1.2366E-09 | -4.6825E-12 | 0 | 0 | 0 |
| 27 | 0 | 1.7694E-05 | 6.0681E-08 | -3.1234E-10 | 3.4879E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4 | mm | 0.11 | printed | Tables 37 to 39 in text.md |
| f_3 | focal length | position 3 | 18.5 | mm | 0.17 | printed | Tables 37 to 39 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 12 is printed as 15.786. It is -15.786, as in table 53,
  which repeats the lens; then the focal length is right.
- Embodiment 14 repeats this lens.
- F-number 2.56 at the short end, 3.34 at the long end. Half field 43.3 degrees at the short end.
- The plane surface 20 in the table is taken as the stop. The text does not say so, but the printed
  distance of the pupil from the display (condition 11, about 4.3 times the picture height) leads
  there.
- The space in front of the cover glass is not printed (called Bf). It is calculated for the screen
  at 1600 mm, the distance of the examples.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
