# Fast camera lens, 14 elements, 48.47 mm, f/1.45

- lens: US11181717B2/example-2
- source: US11181717B2
- example: Numerical example 2, table 2 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.47
- f_number: 1.45
- half_field_deg: 24.05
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
- Stop: surface 15.
- F-number 1.45 (focal length divided by entrance pupil diameter).
- Half field: 24.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.803 | 1.6 | 1.51633 / 64.1 |  |
| 2 | 43.152 | 2.54 | air |  |
| 3 | 72.157 | 6.43 | 2.00100 / 29.1 | asphere |
| 4 | -126.764 | 1.14 | air |  |
| 5 | -76.609 | 1.2 | 1.69895 / 30.1 |  |
| 6 | 81.813 | 0.15 | air |  |
| 7 | 37.369 | 7.1 | 1.72916 / 54.7 |  |
| 8 | -125.742 | 0.19 | air |  |
| 9 | 93.872 | 1.2 | 1.66565 / 35.6 |  |
| 10 | 26.683 | 5.2 | air |  |
| 11 | -101.032 | 1 | 1.69895 / 30.1 |  |
| 12 | 238.841 | 1.47 | air |  |
| 13 | 103.862 | 2.56 | 1.59522 / 67.7 |  |
| 14 | -218.29 | 1.56 | air |  |
| 15 | infinity | 13.02 | air | stop |
| 16 | -24.117 | 4.59 | 1.49700 / 81.5 |  |
| 17 | -16.55 | 1 | 1.61340 / 44.3 |  |
| 18 | 229.062 | 0.18 | air |  |
| 19 | 142.851 | 6.38 | 1.80400 / 46.5 | asphere |
| 20 | -38.835 | 0.22 | air | asphere |
| 21 | 118.844 | 9.93 | 1.49700 / 81.5 |  |
| 22 | -32.68 | 5.53 | air |  |
| 23 | 131.089 | 11.18 | 1.90043 / 37.4 |  |
| 24 | -30.799 | 1.4 | 1.69895 / 30.1 |  |
| 25 | 110.828 | 9.27 | air |  |
| 26 | -27.069 | 1.4 | 1.51742 / 52.4 |  |
| 27 | -116.915 | 11.39 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.06225E-06 | -1.00633E-09 | 1.52206E-12 | -2.70999E-15 |
| 19 | 0 | -2.30462E-06 | -1.47387E-09 | 1.15791E-11 | -5.87714E-14 |
| 20 | 0 | 3.3689E-06 | -1.69809E-09 | 3.33519E-11 | -8.1678E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.47 | mm | 0.194 | printed | Numerical example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The variable spaces have the printed values for an object at infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
