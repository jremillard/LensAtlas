# Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.76

- lens: US10156708B2/example-5
- source: US10156708B2
- example: Example 5, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.9 to 20.28
- f_number: 1.6 to 1.76
- half_field_deg: 29.81 to 25.66
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens and projection type
image display device". It has 9 elements with 4 aspheric surfaces. The focal length is 16.9 to 20.28
mm at f/1.6 to 1.76, with a half field of 29.81 to 25.66 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 16.9 | 1.6 | 29.81 | 8.722 | 1 | 6.839 | 1800 |
| 2 | not given | not given | not given | 4.67 | 5.42 | 6.446 | 1800 |
| 3 | 20.28 | 1.76 | 25.66 | 1 | 9.202 | 6.329 | 1800 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.262 | 2.2 | 1.53116 / 56.04 | asphere |
| 2 | 14.569 | 9.773 | air | asphere |
| 3 | 1024.368 | 1.8 | 1.72916 / 54.68 |  |
| 4 | 24.63 | 11.149 | air |  |
| 5 | 37.661 | 2.6 | 1.72825 / 28.46 |  |
| 6 | 80.55 | d6 | air |  |
| 7 | 20.76 | 4.5 | 1.717 / 47.93 |  |
| 8 | 650.554 | 10 | air |  |
| 9 | infinity | 0.995 | air | stop |
| 10 | -25.366 | 1.2 | 1.83441 / 37.28 | asphere |
| 11 | 1824.594 | 2.556 | air | asphere |
| 12 | -16.904 | 1.1 | 1.738 / 32.26 |  |
| 13 | 36.723 | 6.2 | 1.618 / 63.33 |  |
| 14 | -18.257 | 0.2 | air |  |
| 15 | 88.397 | 7.3 | 1.497 / 81.54 |  |
| 16 | -21.338 | d16 | air |  |
| 17 | 34.964 | 4.8 | 1.48749 / 70.24 |  |
| 18 | -955.076 | d18 | air |  |
| 19 | infinity | 25.75 | 1.5168 / 64.20 | plane plate |
| 20 | infinity | 3.35 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.0696E-06 | -1.8924E-08 | 0 | 0 | 0 |
| 2 | -0.3468 | -5.831E-06 | -8.4055E-08 | 1.1463E-10 | -7.2766E-13 | 0 |
| 10 | 0.303 | 1.4018E-04 | -2.1465E-06 | 9.8215E-09 | 4.2235E-11 | -3.0497E-13 |
| 11 | 0 | 1.9665E-04 | -1.9373E-06 | 1.0638E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.9 | mm | 0.22 | printed | Table 13 |
| f_3 | focal length | position 3 | 20.28 | mm | 0.264 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
