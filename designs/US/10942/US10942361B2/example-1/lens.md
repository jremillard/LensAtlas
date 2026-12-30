# Fast portrait lens, 14 elements, 86.5 mm, f/1.24

- lens: US10942361B2/example-1
- source: US10942361B2
- example: Numerical data 1, table 1 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 86.5
- f_number: 1.24
- half_field_deg: 14.05
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens by Canon with a medium long focal length for a full-frame camera. The second member with
the stop moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d18 |
|---|---|---|---|---|---|---|
| 1 | 86.5 | 1.24 | 14.05 | infinity | 15.315 | 2 |
| 2 | 86.34 | not given | not given | 4100 | 13.14 | 4.175 |
| 3 | 85.64 | not given | not given | 700 | 2.5 | 14.815 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.4564 | 8.2 | 1.59522 / 67.73 |  |
| 2 | 144.7664 | 0.5 | air |  |
| 3 | 68.5861 | 12 | 1.49700 / 81.54 |  |
| 4 | -800 | 2.8 | 1.61340 / 44.27 |  |
| 5 | 57.7047 | d5 | air |  |
| 6 | 55.8845 | 5 | 1.89286 / 20.36 |  |
| 7 | 78.7959 | 0.5 | air |  |
| 8 | 36 | 11.5 | 1.59522 / 67.73 |  |
| 9 | 191.1367 | 3.8524 | air |  |
| 10 | 65.7976 | 2 | 1.85478 / 24.80 | asphere |
| 11 | 25.3489 | 8.5 | air |  |
| 12 | infinity | 4 | air | stop |
| 13 | -67.4064 | 1.6 | 1.64769 / 33.79 |  |
| 14 | 46.6554 | 9 | 1.83481 / 42.72 |  |
| 15 | -56.3647 | 1.7 | air |  |
| 16 | -36.4167 | 1.5 | 1.69895 / 30.13 |  |
| 17 | 69.5252 | 7.5 | 1.90366 / 31.31 |  |
| 18 | -50.0834 | d18 | air |  |
| 19 | 111.1397 | 7 | 1.88300 / 40.80 |  |
| 20 | -56.7163 | 1.7 | 1.62588 / 35.70 |  |
| 21 | 49.5256 | 7 | air |  |
| 22 | -50.0584 | 2.3 | 1.58313 / 59.38 | asphere |
| 23 | infinity | 0.5 | air | asphere |
| 24 | 67.777 | 5.5 | 1.91082 / 35.25 |  |
| 25 | 8469.3686 | 13.5279 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.9208E-06 | -4.657E-10 | 3.5596E-13 | 5.5963E-16 |
| 22 | 0 | -2.7151E-06 | 5.6754E-09 | -4.997E-12 | 1.578E-14 |
| 23 | 0 | -3.0334E-06 | 4.1049E-09 | -4.2155E-12 | 1.1825E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 86.5 | mm | 0.346 | printed | Numerical data 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not mark the stop. Surface 12, the only plane surface between the two halves of
  the second member, is taken as the stop.
- The patent does not print the field. The half field is calculated from the focal length and the
  full-frame image height of 21.64 mm.
- The object distances are measured from surface 1: with them the image stays at the same place.
- The focal lengths for the near objects are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
