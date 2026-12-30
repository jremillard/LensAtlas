# Projection zoom lens 13 to 19.6 mm, embodiment 1

- lens: US10488636B2/embodiment-1
- source: US10488636B2
- example: Tables 1 to 3 in text.md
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
| 1 | 13 | 6.82 | 10.8 | 7.09 | 1 | 32.098 | -0.0001 |
| 2 | 15.9749 | 9.28 | 3.98 | 4.74 | 1.7 | 38.046 | -0.0002 |
| 3 | 19.6 | 9.41 | 0.85 | 0.8 | 2.41 | 44.192 | -0.0002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.406 | 2.3 | 1.834 / 37.35 | element 1 |
| 2 | 26.856 | 6.95 | air |  |
| 3 | -42.177 | 4 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -72.074 | 4.67 | air | asphere |
| 5 | 172.742 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 29.498 | d6 | air |  |
| 7 | 60.448 | 6.79 | 1.74077 / 27.79 | element 4 |
| 8 | -47.004 | 0.4 | air |  |
| 9 | -97.889 | 1.5 | 1.497 / 81.55 | element 5 |
| 10 | 19.566 | 6.48 | air |  |
| 11 | -49.086 | 6 | 1.64769 / 33.79 | element 6 |
| 12 | -16.57 | 1.8 | 1.7725 / 49.6 | cemented, element 7 |
| 13 | -88.107 | d13 | air |  |
| 14 | 90.521 | 5.85 | 1.72 / 46.02 | element 8 |
| 15 | -192.114 | d15 | air |  |
| 16 | 31.766 | 3.55 | 1.6935 / 53.21 | element 9 |
| 17 | 92.11 | 11.32 | air |  |
| 18 | 18.225 | 4.55 | 1.497 / 81.55 | element 10 |
| 19 | -182.965 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 145.815 | 1.5 | 1.834 / 37.35 | element 11 |
| 22 | 11.093 | 4.6 | 1.48749 / 70.44 | cemented, element 12 |
| 23 | -248.139 | 2.68 | air |  |
| 24 | -14.885 | 1.6 | 1.8061 / 40.93 | element 13 |
| 25 | -28.426 | 0.3 | air |  |
| 26 | 73.512 | 4.52 | 1.48749 / 70.44 | element 14, asphere |
| 27 | -17.082 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.3242E-05 | -1.6077E-07 | 2.3526E-10 | 3.8179E-15 | -4.4307E-16 | 5.3461E-19 | -1.5575E-22 |
| 4 | 0 | 7.7677E-05 | -8.0673E-08 | -1.1834E-10 | 6.8269E-13 | 7.5274E-16 | -5.5343E-18 | 5.8313E-21 |
| 26 | 0 | -5.031E-06 | 6.134E-08 | 9.6894E-11 | 2.5985E-12 | 0 | 0 | 0 |
| 27 | 0 | 2.1371E-05 | 1.2977E-07 | -9.0695E-10 | 8.9458E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | Tables 1 to 3 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.078 | printed | Tables 1 to 3 in text.md |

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
