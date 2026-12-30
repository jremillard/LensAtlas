# Projection zoom lens 13 to 19.6 mm, embodiment 4

- lens: US10488636B2/embodiment-4
- source: US10488636B2
- example: Tables 13 to 15 in text.md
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

| position | focal length | d6 | d13 | d17 | d20 | d27 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 13 | 7.07 | 14.03 | 11.32 | 1.08 | 32.097 | 0.0004 |
| 2 | 15.9689 | 9.41 | 5.91 | 10.3 | 1.91 | 37.989 | -0.0002 |
| 3 | 19.6 | 9.41 | 0.8 | 8.06 | 2.87 | 44.349 | 0.0004 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.619 | 2.3 | 1.834 / 37.3 | element 1 |
| 2 | 26.561 | 6.97 | air |  |
| 3 | -56.434 | 4 | 1.53159 / 55.7 | element 2, asphere |
| 4 | -122.828 | 3.75 | air | asphere |
| 5 | 96.207 | 2 | 1.84666 / 23.8 | element 3 |
| 6 | 27.03 | d6 | air |  |
| 7 | 47.758 | 7.41 | 1.74077 / 27.8 | element 4 |
| 8 | -48.276 | 0.37 | air |  |
| 9 | -80.029 | 1.5 | 1.497 / 81.5 | element 5 |
| 10 | 19.29 | 6.73 | air |  |
| 11 | -43.652 | 6 | 1.64769 / 33.8 | element 6 |
| 12 | -16.964 | 1.8 | 1.7725 / 49.6 | cemented, element 7 |
| 13 | -74.271 | d13 | air |  |
| 14 | 89.328 | 6 | 1.6935 / 53.2 | element 8 |
| 15 | -173.557 | 0.3 | air |  |
| 16 | 37.478 | 5.7 | 1.6935 / 53.2 | element 9 |
| 17 | 95.951 | d17 | air |  |
| 18 | 19.081 | 5.75 | 1.497 / 81.5 | element 10 |
| 19 | -122.064 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 226.979 | 1.5 | 1.834 / 37.3 | element 11 |
| 22 | 11.328 | 4.52 | 1.48749 / 70.4 | cemented, element 12 |
| 23 | -146.917 | 2.69 | air |  |
| 24 | -14.356 | 1.6 | 1.8061 / 40.9 | element 13 |
| 25 | -24.687 | 0.3 | air |  |
| 26 | 80.889 | 4.6 | 1.48749 / 70.4 | element 14, asphere |
| 27 | -16.897 | d27 | air | asphere |
| 28 | infinity | 1 | 1.5168 / 64.1 | plane plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.416E-05 | -1.5267E-07 | 2.4149E-10 | -4.156E-14 | -4.4089E-16 | 7.4596E-19 | -5.3286E-22 |
| 4 | 0 | 6.942E-05 | -8.6568E-08 | -1.1318E-10 | 7.3276E-13 | 6.6358E-16 | -6.2146E-18 | 6.4916E-21 |
| 26 | 0 | 3.2161E-07 | -2.9004E-08 | 1.3655E-09 | -5.0207E-12 | 0 | 0 | 0 |
| 27 | 0 | 2.234E-05 | 6.3343E-08 | 8.9989E-11 | 3.0536E-12 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | Tables 13 to 15 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.078 | printed | Tables 13 to 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 15 is printed as -17.3557. It is -173.557, as in table
  69, which repeats the lens; then the focal length is right.
- Embodiment 18 repeats this lens.
- F-number 2.55 at the short end, 3.34 at the long end. Half field 42.1 degrees at the short end.
- The plane surface 20 in the table is taken as the stop. The text does not say so, but the printed
  distance of the pupil from the display (condition 11, about 4.3 times the picture height) leads
  there.
- The space in front of the cover glass is not printed (called Bf). It is calculated for the screen
  at 1600 mm, the distance of the examples.
- The distance to the image is not printed. It is the calculated focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
