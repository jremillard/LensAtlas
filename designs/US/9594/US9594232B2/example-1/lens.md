# Compact camera lens, 6 elements, 11.9 mm, f/1.85

- lens: US9594232B2/example-1
- source: US9594232B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.9
- f_number: 1.85
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: AI

## Description

A compact camera lens by Ability Enterprise from the patent "Optical lens". It has 6 elements with
12 aspheric surfaces. The focal length is 11.9 mm at f/1.85, with a half field of 32.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 8.538 | 1.17 | 1.85 / 40 | asphere |
| 3 | 13.616 | 0.64 | air | asphere |
| 4 | -37.808 | 0.45 | 1.61 / 26.65 | asphere |
| 5 | 10.837 | 0.2 | air | asphere |
| 6 | 8.223 | 2.89 | 1.535 / 57 | asphere |
| 7 | -6.619 | 0.1 | air | asphere |
| 8 | 7.736 | 1.37 | 1.64 / 24 | asphere |
| 9 | 4.735 | 2.67 | air | asphere |
| 10 | -27.026 | 2.44 | 1.535 / 57 | asphere |
| 11 | -3.136 | 0.27 | air | asphere |
| 12 | -93.453 | 0.95 | 1.535 / 57 | asphere |
| 13 | 2.897 | 1.05 | air | asphere |
| 14 | infinity | 0.3 | 1.5233 / 54.517 | plane plate |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.5 | 1.5167 / 64.167 | plane plate |
| 17 | infinity | 1.2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.61 | 1.2E-03 | -9.595E-05 | 6.236E-06 | -3.756E-07 | 1.425E-08 | 0 |
| 3 | 0 | -8.54E-04 | -4.1834E-05 | 1.7561E-05 | -1.3581E-06 | 3.62E-08 | 0 |
| 4 | -44.74554 | 1.193E-03 | -9.144E-05 | 6.472E-06 | -4.15E-07 | -1.2525E-08 | 0 |
| 5 | 2.981823 | 1.234E-03 | -6.816E-05 | -3.177E-06 | 2.98E-08 | 1.719E-09 | 0 |
| 6 | 0 | -1.038E-03 | -2.47E-05 | 3.5952E-06 | -2.063E-07 | 3.568E-09 | 0 |
| 7 | -10.5108 | -3.03E-03 | 1.286E-04 | -8.939E-06 | 3.2E-07 | -6.6E-09 | 0 |
| 8 | -1.021439 | -9.023E-04 | 4.1594E-05 | -2.4416E-07 | -6.682E-09 | -8.021E-10 | 0 |
| 9 | -5.519108 | 2.447086E-03 | -1.2675082E-04 | 8.0085112E-06 | -2.1787441E-07 | 1.8467446E-09 | 0 |
| 10 | -3.885656 | 3.165E-04 | -1.261E-04 | 1.1283E-05 | -6.9186E-07 | 1.8303E-08 | -1.866E-10 |
| 11 | -6.748573 | -1.632E-03 | -1.4E-04 | 2.298E-05 | -1.294E-06 | 2.536E-08 | -3.213E-11 |
| 12 | 0 | -5.5E-03 | -1.69E-04 | 4.7655E-05 | -3.2E-06 | 9.046E-08 | -8.894E-10 |
| 13 | -7.198051 | -4.34E-03 | 2.174E-04 | -7.4581E-06 | 1.324E-07 | -1.03253E-09 | 1.2604E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.9 | mm | 0.1904 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Indices, radii and spaces are printed with two decimals only, so the focal length and the image
  place follow only roughly.
- The patent prints an image height of 8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
