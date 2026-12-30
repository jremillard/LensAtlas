# Projection zoom lens 13.8 to 20.5 mm, embodiment 9

- lens: US10488636B2/embodiment-9
- source: US10488636B2
- example: Tables 33 to 35 in text.md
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
| 1 | 13.8 | 6.24 | 11.23 | 7.68 | 0.97 | 32.077 | -0.0004 |
| 2 | 16.8254 | 8.79 | 4.26 | 5.53 | 1.58 | 37.998 | -0.0001 |
| 3 | 20.5 | 9.13 | 0.8 | 1.8 | 2.21 | 44.138 | 0.0002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.867 | 2 | 1.7552 / 27.53 | element 1 |
| 2 | 30.251 | 5.52 | air |  |
| 3 | -36.475 | 4.27 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -57.69 | 6.22 | air | asphere |
| 5 | 344.426 | 2 | 1.84666 / 23.78 | element 3 |
| 6 | 31.478 | d6 | air |  |
| 7 | 67.766 | 6.71 | 1.78472 / 25.72 | element 4 |
| 8 | -51.452 | 1.16 | air |  |
| 9 | -141.511 | 1.5 | 1.497 / 81.61 | element 5 |
| 10 | 19.824 | 7.19 | air |  |
| 11 | -36.834 | 6 | 1.6727 / 32.17 | element 6 |
| 12 | -17.103 | 1.8 | 1.7725 / 49.62 | cemented, element 7 |
| 13 | -69.964 | d13 | air |  |
| 14 | 124.592 | 6 | 1.72 / 46.02 | element 8 |
| 15 | -124.592 | d15 | air |  |
| 16 | 30.372 | 3.78 | 1.6935 / 53.21 | element 9 |
| 17 | 79.326 | 10.94 | air |  |
| 18 | 18.479 | 4.64 | 1.497 / 81.55 | element 10 |
| 19 | -221.173 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 132.941 | 1.5 | 1.834 / 37.35 | element 11 |
| 22 | 11.072 | 4.89 | 1.48749 / 70.44 | cemented, element 12 |
| 23 | -112.557 | 2.54 | air |  |
| 24 | -15.967 | 1.75 | 1.8061 / 40.93 | element 13 |
| 25 | -34.153 | 0.61 | air |  |
| 26 | 80.48 | 4.54 | 1.48749 / 70.44 | element 14 |
| 27 | -18.048 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.17 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 8.5185E-05 | -1.6323E-07 | 2.3812E-10 | 7.1995E-16 | -4.4456E-16 | 5.6391E-19 | -1.3912E-22 |
| 4 | 0 | 7.9789E-05 | -7.4696E-08 | -1.2153E-10 | 6.697E-13 | 8.6264E-16 | -5.144E-18 | 6.1909E-21 |
| 27 | 0 | 2.1623E-05 | 8.7304E-09 | 2.1191E-10 | -2.5309E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.8 | mm | 0.055 | printed | Tables 33 to 35 in text.md |
| f_3 | focal length | position 3 | 20.5 | mm | 0.082 | printed | Tables 33 to 35 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: C14 of surface 4 is printed as -5.1440E-08. It is -5.1440E-18, as in table 58,
  which repeats the lens. Table 58 also has 8.6234E-16 for C12; here it is 8.6264E-16.
- Embodiment 15 repeats this lens.
- F-number 2.55 at the short end, 3.34 at the long end. Half field 40.4 degrees at the short end.
- The plane surface 20 in the table is taken as the stop. The text does not say so, but the printed
  distance of the pupil from the display (condition 11, about 4.3 times the picture height) leads
  there.
- The space in front of the cover glass is not printed (called Bf). It is calculated for the screen
  at 1600 mm, the distance of the examples.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
