# Wide-angle camera lens with inner focusing, 11 elements, 18.54 mm, f/2.88 to 2.92

- lens: US9594231B2/example-1
- source: US9594231B2
- example: Example 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.54
- f_number: 2.88 to 2.92
- half_field_deg: 50.29 to 49.76
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle camera lens with inner focusing by Tamron from the patent "Inner focusing lens". It has
11 elements with 8 aspheric surfaces. The focal length is 18.54 mm at f/2.88 to 2.92, with a half
field of 50.29 to 49.76 degrees. One lens inside moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 18.54 | 2.88 | 50.29 | infinity | 1.472 | 6.519 |
| 2 | not given | 2.92 | 49.76 | 158 | 2.318 | 5.674 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.832 | 2 | 1.5935 / 67.00 |  |
| 2 | 15.623 | 6.886 | air |  |
| 3 | 29.397 | 1.5 | 1.497 / 81.61 |  |
| 4 | 13.122 | 5.883 | air |  |
| 5 | 52.568 | 1.3 | 1.592 / 67.02 | asphere |
| 6 | 12.91 | 3.068 | air | asphere |
| 7 | 30.333 | 2.265 | 1.881 / 40.14 |  |
| 8 | 141.737 | 12.099 | air |  |
| 9 | 24.676 | 1 | 1.881 / 40.14 |  |
| 10 | 13.601 | 5.292 | 1.4875 / 70.44 |  |
| 11 | -35.502 | 1.3 | air |  |
| 12 | infinity | 2.425 | air | stop |
| 13 | 30.85 | 4.386 | 1.4971 / 81.56 | asphere |
| 14 | -18.338 | d14 | air | asphere |
| 15 | 45.781 | 0.8 | 1.729 / 54.04 | asphere |
| 16 | 19.193 | d16 | air | asphere |
| 17 | -68.737 | 2.535 | 1.497 / 81.61 |  |
| 18 | -25.555 | 0.1 | air |  |
| 19 | -329.577 | 4.036 | 1.497 / 81.61 |  |
| 20 | -23.042 | 0.329 | air |  |
| 21 | -400 | 1.2 | 1.882 / 37.22 | asphere |
| 22 | 26.785 | 22.106 | air | asphere |
| 23 | infinity | 2.5 | 1.5168 / 64.20 | plane plate |
| 24 | infinity | 1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.6625E-05 | 3.0031E-07 | -1.7989E-09 | 5.7847E-12 |
| 6 | 0 | -6.8334E-05 | 8.4364E-09 | -1.2228E-09 | -9.8374E-12 |
| 13 | 0 | -2.2269E-05 | 1.1253E-09 | -1.056E-09 | -3.1969E-12 |
| 14 | 0 | 5.1791E-05 | -5.2286E-07 | 4.0083E-09 | -2.3692E-11 |
| 15 | 0 | 2.0348E-05 | -1.1141E-06 | 1.4175E-08 | -5.7786E-11 |
| 16 | 0 | 2.158E-05 | -8.9505E-07 | 1.278E-08 | -5.7413E-11 |
| 21 | 0 | -2.4151E-05 | -1.3394E-07 | 2.2182E-09 | -7.5852E-12 |
| 22 | 0 | -3.5206E-06 | -1.2925E-07 | 2.2655E-09 | -8.5817E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 25.606 for the thickness after surface 22. With 22.106 the focal length, the
  image place and the total length come out, so 22.106 is used.
- The table prints A10 of surface 14 as +2.3692e-11. The sister examples have a minus there, and
  only with the minus is the image sharp. The minus is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
