# Zoom lens, 7 elements, 5.033 to 28.78 mm, f/3.45 to 6.15

- lens: US8570664B2/table-6
- source: US8570664B2
- example: Table 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.033 to 28.78
- f_number: 3.45 to 6.15
- half_field_deg: 40 to 7.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hong Fu Jin Precision Industry (ShenZhen) Co., Ltd. from the patent "Zoom lens
system". It has 7 elements and 6 aspheric surfaces. The focal length is 5.033 to 28.78 mm at f/3.45
to 6.15, with a half field of 40 to 7.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.033 | 3.45 | 40 | 21.38 | 6.051 | 3.077 |
| 2 | 17.82 | 5.15 | 12.335 | 3.223 | 18.94 | 2.921 |
| 3 | 28.78 | 6.15 | 7.715 | 0.3 | 29.224 | 4.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -125.0187 | 0.7 | 1.821 / 42.71 | element 1, asphere |
| 2 | 6.560378 | 1.756 | air | asphere |
| 3 | 9.652 | 2.396 | 1.847 / 23.78 | element 2 |
| 4 | 19.269 | d4 | air |  |
| 5 | 9.281855 | 1.295 | 1.801 / 45.45 | element 3, asphere |
| 6 | 46.52185 | 0.1 | air | asphere |
| 7 | 6.521 | 1.164 | 1.741 / 52.6 | element 4 |
| 8 | 14.319 | 1.09 | 1.847 / 23.78 | element 5 |
| 9 | 4.934 | 1.015 | air |  |
| 10 | -86.41501 | 0.893 | 1.531 / 55.75 | element 6, asphere |
| 11 | -10.28002 | 0.5 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -67.317 | 0.95 | 1.773 / 49.57 | element 7 |
| 14 | -21.019 | d14 | air |  |
| 15 | infinity | 0.3 | 1.52 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.52 / 64.2 |  |
| 18 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -372.8928 | -1.4945826E-05 | 2.9255894E-06 | -4.2898424E-08 | -2.8073063E-10 | 6.5706444E-12 | 4.6730833E-15 | 1.1921464E-16 |
| 2 | 0.02221197 | -1.5791223E-04 | -5.2545975E-06 | 3.7082278E-07 | -1.7539774E-08 | 1.3271629E-10 | 1.6684308E-12 | -6.6473219E-14 |
| 5 | 0.3854655 | -3.820942E-04 | 5.0598402E-07 | 1.8219305E-07 | -5.9434353E-08 | -5.8087949E-10 | 6.9393231E-10 | -3.504407E-11 |
| 6 | 129.9844 | -4.6802677E-04 | 1.1075687E-05 | -5.5376959E-07 | -4.9126047E-08 | 3.0430274E-09 | 3.5814826E-10 | -3.3612306E-11 |
| 10 | -5673.337 | -1.6357099E-03 | 1.708832E-04 | -3.2200392E-06 | 1.2349572E-07 | 1.4236873E-07 | 1.9537233E-08 | -3.0743549E-09 |
| 11 | -1.642425 | -5.3388651E-04 | 1.7964967E-05 | -5.8194269E-06 | 2.6425244E-06 | 4.9296363E-08 | -2.215772E-08 | 6.8878413E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.033 | mm | 0.0201 | printed | lens table of Table 6 in text.md |
| f_2 | focal length | position 2 | 17.82 | mm | 0.0713 | printed | lens table of Table 6 in text.md |
| f_3 | focal length | position 3 | 28.78 | mm | 0.115 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
