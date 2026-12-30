# Miniature camera lens, 6 elements, 4.75 mm, f/1.65

- lens: US11733494B2/embodiment-2
- source: US11733494B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 1.65
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.75 mm at f/1.65, with a half field
of 39.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.63 | air | stop |
| 2 | 1.853 | 0.876 | 1.497 / 81.6 | 1 in the patent, element 1, asphere |
| 3 | 6.07 | 0.178 | air | 2 in the patent, asphere |
| 4 | 4.45 | 0.281 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 3.616 | 0.419 | air | 4 in the patent, asphere |
| 6 | 77.109 | 0.42 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 33.236 | 0.167 | air | 6 in the patent, asphere |
| 8 | 8.398 | 0.36 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 5.213 | 0.3 | air | 8 in the patent, asphere |
| 10 | 6.401 | 0.793 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | -2.078 | 0.37 | air | 10 in the patent, asphere |
| 12 | -5.044 | 0.476 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 1.923 | 0.4 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.44 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.28134 | 0.0036891 | 0.0060085 | -0.013594 | 0.025035 | -0.029427 | 0.021973 | -0.010174 | 0.0026598 | -0.00030677 |
| 3 | 9.5306 | -0.034115 | 0.0057173 | 0.026459 | -0.081463 | 0.12098 | -0.10548 | 0.05393 | -0.014985 | 0.0017421 |
| 4 | 9.8234 | -0.070454 | 0.021262 | -0.021225 | 0.091718 | -0.19528 | 0.23019 | -0.15645 | 0.057417 | -0.0088757 |
| 5 | 6.6281 | -0.054686 | 0.041607 | -0.18074 | 0.64348 | -1.2789 | 1.5086 | -1.0472 | 0.3946 | -0.062034 |
| 6 | 35.968 | -0.050478 | 0.035861 | -0.16821 | 0.31122 | -0.36376 | 0.24675 | -0.078692 | 0.004642 | 0.0044055 |
| 7 | 99 | -0.092017 | 0.0329 | 0.040827 | -0.28532 | 0.48167 | -0.44567 | 0.247 | -0.07676 | 0.010261 |
| 8 | -59.379 | -0.16489 | 0.076843 | -0.01061 | -0.040284 | -0.019923 | 0.084005 | -0.061832 | 0.018792 | -0.0021256 |
| 9 | -99 | -0.071628 | -0.078251 | 0.19521 | -0.24099 | 0.17747 | -0.077758 | 0.019979 | -0.0027943 | 0.00016493 |
| 10 | -89.531 | 0.038123 | -0.073453 | 0.082875 | -0.062144 | 0.030008 | -0.0092386 | 0.0017156 | -0.00017251 | 7.1651e-06 |
| 11 | -1.5231 | 0.087098 | -0.081249 | 0.04583 | -0.020268 | 0.0050357 | -0.00072951 | 6.104e-05 | -2.7319e-06 | 5.1566e-08 |
| 12 | -0.40223 | -0.11898 | 0.0044834 | -0.0063016 | 0.00038352 | -1.0468e-05 | 1.2364e-05 | -1.8133e-06 | 1.1689e-07 | -2.8702e-09 |
| 13 | -9.4025 | -0.080404 | 0.039307 | -0.014878 | 0.0040209 | -0.00075256 | 9.2056e-05 | -6.903e-06 | 2.8667e-07 | -5.0485e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.63 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
- Seven aspheric terms are misprinted in the text of the patent and corrected here (surface numbers
  of the patent; printed value, value used): surface 3 A16 -0.13645, -0.15645; surface 4 A14 1.3086,
  1.5086; surface 5 A18 4.642e-05, 4.642e-03; surface 9 A16 7.7156e-03, 1.7156e-03; surface 11 A6
  0.044834, 0.0044834, A12 -4.0468e-05, -1.0468e-05 and A14 1.2364e-03, 1.2364e-05. Embodiment 1 has
  nearly the same digits at most of these places, and with all seven the blur falls from about 1 mm
  to 0.004 mm from the axis to 24 degrees.
