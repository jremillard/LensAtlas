# Projection zoom lens, 8 elements, 16.9 to 20.28 mm, f/1.6 to 1.71

- lens: US10156708B2/example-6
- source: US10156708B2
- example: Example 6, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.9 to 20.28
- f_number: 1.6 to 1.71
- half_field_deg: 29.88 to 25.71
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens and projection type
image display device". It has 8 elements with 4 aspheric surfaces. The focal length is 16.9 to 20.28
mm at f/1.6 to 1.71, with a half field of 29.88 to 25.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/1.6 for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 16.9 | 1.6 | 29.88 | 12.691 | 0.75 | 6.252 | 1800 |
| 2 | not given | not given | not given | 6.314 | 3.896 | 6.298 | 1800 |
| 3 | 20.28 | 1.71 | 25.71 | 1 | 7.028 | 6.351 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.573 | 1.4 | 1.7432 / 49.34 |  |
| 2 | 19.615 | 2.562 | air |  |
| 3 | 36.052 | 2.2 | 1.53116 / 56.04 | asphere |
| 4 | 16.312 | 8.698 | air | asphere |
| 5 | 43.17 | 3.6 | 1.762 / 40.10 |  |
| 6 | -727.779 | d6 | air |  |
| 7 | 29.299 | 4.2 | 1.744 / 44.79 |  |
| 8 | -2418.371 | 12.677 | air |  |
| 9 | infinity | 6.5 | air | stop |
| 10 | -20.402 | 1.6 | 1.82115 / 24.06 | asphere |
| 11 | 109.296 | 3.296 | air | asphere |
| 12 | -48.795 | 4 | 1.59522 / 67.73 |  |
| 13 | -21.983 | 0.1 | air |  |
| 14 | 413.917 | 8 | 1.497 / 81.54 |  |
| 15 | -18.348 | d15 | air |  |
| 16 | 43.904 | 4.4 | 1.48749 / 70.24 |  |
| 17 | -184.265 | d17 | air |  |
| 18 | infinity | 25.75 | 1.5168 / 64.20 | plane plate |
| 19 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.1515E-06 | -4.9414E-08 | 1.3814E-10 | 0 |
| 4 | -0.7501 | -2.8248E-05 | -1.1195E-07 | 4.1416E-10 | -7.7085E-13 |
| 10 | -2 | -5.8045E-05 | -8.8805E-08 | -3.8033E-10 | -1.221E-12 |
| 11 | -1 | 2.6899E-05 | 9.1087E-09 | -1.163E-10 | -4.4205E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.9 | mm | 0.22 | printed | Table 16 |
| f_3 | focal length | position 3 | 20.28 | mm | 0.264 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
