# Camera lens, 6 elements, 46.3 mm, f/2.46

- lens: US9851583B2/embodiment-2
- source: US9851583B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 46.3
- f_number: 2.46
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung from the patent "Single focus lens and photographic apparatus including the
same". It has 6 elements with 5 aspheric surfaces. The focal length is 46.3 mm at f/2.46, with a
half field of 25.5 degrees. One lens behind the stop moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 46.3 | 2.46 | 25.5 | infinity | 1.5 | 6.7842 |
| 2 | not given | not given | not given | 414.4 | 4.2254 | 4.0587 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.71847 | 2.5 | 1.741274 / 27.7522 |  |
| 2 | -190.46052 | 3.254609 | air |  |
| 3 | 23.52585 | 4.696218 | 1.739913 / 48.9114 | asphere |
| 4 | -57.69 | 1 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | 100.27104 | 1.4 | 1.555334 / 49.0224 |  |
| 7 | 17.21972 | d7 | air | asphere |
| 8 | 37.16506 | 8.326005 | 1.881003 / 40.1388 |  |
| 9 | -14.72995 | 1.4 | 1.698949 / 30.0657 |  |
| 10 | 39.31221 | 6.938978 | air |  |
| 11 | -96.54037 | 2.2 | 1.521888 / 60.3741 | asphere |
| 12 | -1000 | 21 | air | asphere |
| 13 | infinity | 3 | 1.516798 / 64.1983 | plane plate |
| 14 | infinity | 0.975592 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.021743 | -1.16656E-05 | 1.47817E-08 | -5.80821E-10 | 1.99731E-12 |
| 4 | 1.530694 | 1.57708E-05 | -6.91809E-08 | 1.65013E-12 | 8.16926E-13 |
| 7 | 0.630755 | -2.69634E-05 | 1.16552E-07 | -1.42481E-09 | 2.47552E-12 |
| 11 | -5.314901 | -1.81046E-04 | 1.50219E-07 | -2.94349E-09 | -6.13699E-12 |
| 12 | -20 | -1.47462E-04 | 3.39083E-07 | -2.93061E-09 | 7.86007E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.3 | mm | 0.185 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance of position 2: the patent says 400 mm "for example". At the distance given here,
  calculated, the image lies at the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.
