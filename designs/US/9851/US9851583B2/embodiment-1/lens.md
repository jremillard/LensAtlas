# Camera lens, 6 elements, 44.9 mm, f/2.46

- lens: US9851583B2/embodiment-1
- source: US9851583B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 44.9
- f_number: 2.46
- half_field_deg: 26.38
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung from the patent "Single focus lens and photographic apparatus including the
same". It has 6 elements with 5 aspheric surfaces. The focal length is 44.9 mm at f/2.46, with a
half field of 26.38 degrees. One lens behind the stop moves for focusing.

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
| 1 | 44.9 | 2.46 | 26.38 | infinity | 1.8613 | 7.7245 |
| 2 | not given | not given | not given | 426.3 | 4.364 | 5.2217 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.82927 | 1.3 | 1.75211 / 25.047 |  |
| 2 | -80.13103 | 0.8 | air |  |
| 3 | 25.22 | 4.263293 | 1.7396 / 49.110 | asphere |
| 4 | -38.83606 | 1 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | 873.72519 | 1.3 | 1.5147 / 63.779 |  |
| 7 | 18.08647 | d7 | air | asphere |
| 8 | 49.77955 | 4.716424 | 1.8810035 / 40.138 |  |
| 9 | -13.24554 | 1.3 | 1.6989493 / 30.065 |  |
| 10 | 83.32283 | 9.511499 | air |  |
| 11 | -31.81216 | 2.223034 | 1.5147 / 63.779 | asphere |
| 12 | -78.70767 | 17 | air | asphere |
| 13 | infinity | 3 | 1.5167983 / 64.197 | plane plate |
| 14 | infinity | 0.96739 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.061558 | -1.29335E-05 | 1.08302E-08 | -5.32162E-10 | 2.91536E-12 |
| 4 | 0.052227 | 1.77798E-05 | -6.64286E-08 | 2.207E-11 | 1.42804E-12 |
| 7 | 0.737055 | -2.33004E-05 | 1.82605E-07 | -2.05479E-09 | 1.64279E-11 |
| 11 | 0.087308 | -1.77753E-04 | 2.87632E-07 | -2.01214E-09 | -6.73457E-12 |
| 12 | 11.506874 | -1.36722E-04 | 4.55649E-07 | -2.10447E-09 | 3.75407E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 44.9 | mm | 0.18 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance of position 2: the patent says 400 mm "for example". At the distance given here,
  calculated, the image lies at the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.
