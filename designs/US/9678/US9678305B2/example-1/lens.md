# Camera lens with inner focusing, 6 elements, 27.5462 mm, f/2.884 to 2.8985

- lens: US9678305B2/example-1
- source: US9678305B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 27.5462
- f_number: 2.884 to 2.8985
- half_field_deg: 38.5881 to 38.3233
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with inner focusing by Tamron from the patent "Inner focus lens". It has 6 elements
with 6 aspheric surfaces. The focal length is 27.5462 mm at f/2.884 to 2.8985, with a half field of
38.5881 to 38.3233 degrees.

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
| 1 | 27.5462 | 2.884 | 38.5881 | infinity | 20.29 | 1.0688 | 6.8075 | 15.6482 |
| 2 | not given | 2.8985 | 38.3233 | 319.5 | 21.07 | 1.8929 | 5.9834 | 15.6482 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.65 | 1.51872 / 64.00 | plane plate |
| 2 | infinity | 0.5 | air |  |
| 3 | infinity | 3.8293 | air | stop |
| 4 | -9.4944 | 2.864 | 1.83945 / 42.47 |  |
| 5 | -5.8201 | 0.65 | 1.81184 / 33.03 |  |
| 6 | -16.1384 | 0.2 | air |  |
| 7 | 22.3959 | 3.2615 | 1.85639 / 39.85 | asphere |
| 8 | -18.3976 | d8 | air | asphere |
| 9 | 19.3324 | 0.65 | 1.82917 / 23.86 | asphere |
| 10 | 10.5762 | d10 | air | asphere |
| 11 | -17.1418 | 4.1419 | 1.74689 / 49.07 | asphere |
| 12 | -12.0908 | 2.877 | air | asphere |
| 13 | -22.5833 | 1 | 1.8393 / 37.09 |  |
| 14 | -77.3086 | d14 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -4.44632E-05 | -3.60976E-08 | 9.18001E-09 | -2.80183E-11 |
| 8 | 0 | 5.4454E-05 | 2.72131E-07 | 3.22891E-09 | 9.43255E-12 |
| 9 | 0 | -2.70854E-05 | -2.61994E-06 | 2.06465E-08 | -1.04244E-10 |
| 10 | 0 | 3.25644E-05 | -3.06186E-06 | -3.22202E-09 | 7.4239E-11 |
| 11 | 0 | 1.76311E-04 | 1.34885E-06 | -1.04265E-08 | 3.35661E-12 |
| 12 | 0 | 1.19215E-04 | 5.79903E-07 | 2.49765E-09 | -1.46183E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.5462 | mm | 0.11 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the shortest object distance. It is calculated: at this distance the
  image lies at the printed place.
- The table was read by an AI from the text of the patent and traced before it was taken.
