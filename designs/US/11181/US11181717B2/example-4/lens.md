# Fast camera lens, 13 elements, 48.49 mm, f/1.45

- lens: US11181717B2/example-4
- source: US11181717B2
- example: Numerical example 4, table 4 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.49
- f_number: 1.45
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
- F-number 1.45 (focal length divided by entrance pupil diameter).
- Half field: 24.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.845 | 1.6 | 1.51633 / 64.1 |  |
| 2 | 40.231 | 10.21 | air |  |
| 3 | -39.96 | 1.4 | 1.85478 / 24.8 |  |
| 4 | 134.859 | 7.36 | 1.90043 / 37.4 |  |
| 5 | -50.254 | 0.13 | air |  |
| 6 | 61.001 | 5.39 | 2.05090 / 26.9 |  |
| 7 | -522.772 | 0.14 | air |  |
| 8 | 30.176 | 9.14 | 1.49700 / 81.5 |  |
| 9 | -268.608 | 1.4 | 1.65412 / 39.7 |  |
| 10 | 23.469 | 7.1 | air |  |
| 11 | infinity | 13.04 | air | stop |
| 12 | -29.446 | 4.98 | 1.49700 / 81.5 |  |
| 13 | -17.515 | 1 | 1.62004 / 36.3 |  |
| 14 | 2313.154 | 0.29 | air |  |
| 15 | 83.134 | 6.86 | 1.85400 / 40.4 | asphere |
| 16 | -49.433 | 0.34 | air | asphere |
| 17 | -171.026 | 5.9 | 1.49700 / 81.5 |  |
| 18 | -34.452 | 3.28 | air |  |
| 19 | -602.391 | 11.94 | 1.59522 / 67.7 |  |
| 20 | -24.073 | 1.4 | 1.60342 / 38.0 |  |
| 21 | -54.787 | 9.04 | air |  |
| 22 | -31.495 | 1.4 | 1.51742 / 52.4 |  |
| 23 | -236.395 | 13.23 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -1.65247E-06 | 2.56006E-09 | -2.53295E-12 | 6.02587E-15 |
| 16 | 0 | 3.95316E-06 | 2.77461E-09 | -1.56218E-12 | 9.60949E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.49 | mm | 0.194 | printed | Numerical example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
