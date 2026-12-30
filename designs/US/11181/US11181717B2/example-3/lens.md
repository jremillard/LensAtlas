# Fast camera lens, 13 elements, 48.49 mm, f/1.85

- lens: US11181717B2/example-3
- source: US11181717B2
- example: Numerical example 3, table 3 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.49
- f_number: 1.85
- half_field_deg: 24.04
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
- Stop: surface 11.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 24.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.062 | 1.4 | 1.51742 / 52.4 |  |
| 2 | 140.901 | 0.79 | air |  |
| 3 | 1095.628 | 7.07 | 1.80400 / 46.5 |  |
| 4 | -22.856 | 1.4 | 1.80610 / 33.3 |  |
| 5 | -86.499 | 0.15 | air |  |
| 6 | 56.127 | 4.12 | 2.00100 / 29.1 |  |
| 7 | -154.674 | 0.15 | air |  |
| 8 | 30.264 | 5.64 | 1.49700 / 81.5 |  |
| 9 | -134.322 | 1.2 | 1.80610 / 33.3 |  |
| 10 | 27.379 | 4.47 | air |  |
| 11 | infinity | 12.07 | air | stop |
| 12 | -25.726 | 4.13 | 1.53775 / 74.7 |  |
| 13 | -16.107 | 1 | 1.58144 / 40.8 |  |
| 14 | -939.774 | 0.19 | air |  |
| 15 | 94.103 | 5.64 | 1.80400 / 46.5 | asphere |
| 16 | -47.404 | 2.99 | air | asphere |
| 17 | -155.612 | 7.09 | 1.49700 / 81.5 |  |
| 18 | -28.031 | 1.9 | air |  |
| 19 | 139.996 | 7.64 | 1.83481 / 42.7 |  |
| 20 | -37.804 | 1.4 | 1.51742 / 52.4 |  |
| 21 | 49.931 | 8.68 | air |  |
| 22 | -26.373 | 1.4 | 1.85478 / 24.8 |  |
| 23 | -52.495 | 11.48 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 1.06072E-06 | 8.78919E-09 | -9.37531E-12 | -4.28705E-14 |
| 16 | 0 | 9.84757E-06 | 1.00124E-08 | 2.52238E-11 | -1.03065E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.49 | mm | 0.194 | printed | Numerical example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
