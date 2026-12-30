# Camera lens with inner focusing, 7 elements, 48.4962 mm, f/2.884 to 2.9589

- lens: US9678305B2/example-2
- source: US9678305B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 48.4962
- f_number: 2.884 to 2.9589
- half_field_deg: 21.9113 to 20.799
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with inner focusing by Tamron from the patent "Inner focus lens". It has 7 elements
with 6 aspheric surfaces. The focal length is 48.4962 mm at f/2.884 to 2.9589, with a half field of
21.9113 to 20.799 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | image height | d8 | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 48.4962 | 2.884 | 21.9113 | infinity | 21.63 | 1.2021 | 6.9558 | 16.1817 |
| 2 | not given | 2.9589 | 20.799 | 300.8 | 21.63 | 3.4333 | 4.7246 | 16.1817 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.978 | 3.1723 | 1.49845 / 81.21 |  |
| 2 | -179.8468 | 0.5 | air |  |
| 3 | infinity | 3.7714 | air | stop |
| 4 | -24.8117 | 1.6114 | 1.49845 / 81.21 |  |
| 5 | -17.9439 | 0.65 | 1.73432 / 28.10 |  |
| 6 | 47.4504 | 0.6736 | air |  |
| 7 | 28.5683 | 2.9298 | 1.88765 / 36.97 | asphere |
| 8 | -23.6412 | d8 | air | asphere |
| 9 | 38.573 | 0.65 | 1.62518 / 57.96 | asphere |
| 10 | 12.3652 | d10 | air | asphere |
| 11 | -19.3415 | 1.4124 | 2.00912 / 28.91 | asphere |
| 12 | -17.3396 | 8.4378 | air | asphere |
| 13 | -13.9954 | 1 | 1.58481 / 40.61 |  |
| 14 | -20.2884 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.3114E-05 | 1.77167E-08 | -2.98858E-10 | 2.27493E-11 |
| 8 | 0 | 3.9494E-06 | -5.26041E-08 | -8.87342E-11 | 1.87394E-11 |
| 9 | 0 | 7.42096E-06 | -1.53328E-06 | 1.49734E-08 | -4.71441E-11 |
| 10 | 0 | 1.80928E-05 | -1.60282E-06 | 6.53719E-09 | 3.47436E-12 |
| 11 | 0 | 1.40765E-04 | 4.99455E-07 | -1.94373E-09 | -9.37987E-12 |
| 12 | 0 | 1.0435E-04 | 3.22665E-07 | 6.062E-10 | -1.72843E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.4962 | mm | 0.194 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the shortest object distance. It is calculated: at this distance the
  image lies at the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.
