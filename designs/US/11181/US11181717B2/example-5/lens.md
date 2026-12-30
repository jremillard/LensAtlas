# Fast wide-angle lens, 15 elements, 33.99 mm, f/1.45

- lens: US11181717B2/example-5
- source: US11181717B2
- example: Numerical example 5, table 5 in text.md
- type: wide-angle lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.99
- f_number: 1.45
- half_field_deg: 32.48
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens by Canon for a full-frame camera without a mirror. The second member moves for focusing;
the last lenses stand close to the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number 1.45 (focal length divided by entrance pupil diameter).
- Half field: 32.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.704 | 1.7 | 1.48749 / 70.2 |  |
| 2 | 27.528 | 12.7 | air |  |
| 3 | -74.506 | 2.35 | 1.90366 / 31.3 |  |
| 4 | -66.709 | 10.49 | air |  |
| 5 | -39.06 | 1.4 | 1.69895 / 30.1 |  |
| 6 | 32.163 | 12.34 | 1.69680 / 55.5 |  |
| 7 | -53.8 | 0.14 | air |  |
| 8 | 52.777 | 6.5 | 2.00069 / 25.5 |  |
| 9 | -289.716 | 6.34 | air |  |
| 10 | 50.896 | 1.6 | 1.63980 / 34.5 |  |
| 11 | 19.407 | 8.02 | 1.49700 / 81.5 |  |
| 12 | 55.437 | 3.91 | air |  |
| 13 | infinity | 10.21 | air | stop |
| 14 | -25.607 | 5.02 | 1.53775 / 74.7 |  |
| 15 | -15.308 | 1 | 1.66565 / 35.6 |  |
| 16 | -164.509 | 0.2 | air |  |
| 17 | 136 | 5.69 | 1.80400 / 46.5 | asphere |
| 18 | -40.871 | 0.25 | air | asphere |
| 19 | -340.43 | 7.58 | 1.59282 / 68.6 |  |
| 20 | -28.398 | 2.47 | air |  |
| 21 | 277.12 | 4.9 | 2.00100 / 29.1 |  |
| 22 | -53.782 | 1.2 | 1.66565 / 35.6 |  |
| 23 | 56.773 | 5.38 | air |  |
| 24 | -50.613 | 6.32 | 1.49700 / 81.5 |  |
| 25 | -23.414 | 1.4 | 1.85478 / 24.8 |  |
| 26 | -65.884 | 12.05 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -1.82238E-06 | 2.05609E-08 | -4.33181E-12 | 9.45378E-14 |
| 18 | 0 | 1.04553E-05 | 2.00801E-08 | -5.6265E-12 | 1.48711E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.99 | mm | 0.136 | printed | Numerical example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
