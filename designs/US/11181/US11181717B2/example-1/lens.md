# Fast camera lens, 14 elements, 51.5 mm, f/1.45

- lens: US11181717B2/example-1
- source: US11181717B2
- example: Numerical example 1, table 1 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 1.45
- half_field_deg: 22.79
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
- Stop: surface 12.
- F-number 1.45 (focal length divided by entrance pupil diameter).
- Half field: 22.79 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.852 | 5.48 | 2.00100 / 29.1 | asphere |
| 2 | -202.067 | 1.22 | air |  |
| 3 | -89.666 | 1.2 | 1.62004 / 36.3 |  |
| 4 | 54.866 | 0.15 | air |  |
| 5 | 38.256 | 6.62 | 1.76385 / 48.5 |  |
| 6 | -160.413 | 0.15 | air |  |
| 7 | 182.744 | 1 | 1.66565 / 35.6 |  |
| 8 | 30.235 | 4.19 | air |  |
| 9 | -410.421 | 1 | 1.72825 / 28.5 |  |
| 10 | 33.431 | 4.68 | 1.76385 / 48.5 |  |
| 11 | 798.612 | 2.11 | air |  |
| 12 | infinity | 12.88 | air | stop |
| 13 | -33.445 | 4.44 | 1.43875 / 94.7 |  |
| 14 | -17.786 | 1 | 1.61340 / 44.3 |  |
| 15 | -53.187 | 0.19 | air |  |
| 16 | 51.699 | 8.29 | 1.83481 / 42.7 |  |
| 17 | -36.557 | 1 | 1.66565 / 35.6 |  |
| 18 | 52.71 | 2.48 | air |  |
| 19 | 163.415 | 6.27 | 1.80400 / 46.6 | asphere |
| 20 | -46.554 | 1.25 | air | asphere |
| 21 | 95.245 | 8.36 | 1.90043 / 37.4 |  |
| 22 | -40.101 | 1 | 1.62004 / 36.3 |  |
| 23 | 62.492 | 7.74 | air |  |
| 24 | -33.197 | 1 | 1.62004 / 36.3 |  |
| 25 | -118.174 | 11.49 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.98602E-07 | -5.53347E-10 | 7.96944E-13 | -1.23679E-15 |
| 19 | 0 | -3.93724E-06 | -8.96103E-09 | 2.91724E-12 | -3.62538E-14 |
| 20 | 0 | 8.43521E-07 | -6.99026E-09 | 3.02543E-12 | -2.99643E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | Numerical example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
