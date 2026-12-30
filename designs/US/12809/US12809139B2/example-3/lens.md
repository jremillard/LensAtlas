# Zoom lens, 20 elements, 16.48 to 291 mm, f/3.61 to 6.9

- lens: US12809139B2/example-3
- source: US12809139B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 291
- f_number: 3.61 to 6.9
- half_field_deg: 43.14 to 2.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SIGMA CORPORATION from the patent "High power zoom lens". It has 20 elements and 6
aspheric surfaces. The focal length is 16.48 to 291 mm at f/3.61 to 6.9, with a half field of 43.14
to 2.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d31 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.61 | 43.14 | 1.3 | 36.5543 | 9.9515 | 12.6529 | 17.839274 |
| 2 | 73.48 | 6.03 | 10.48 | 45.3108 | 14.0107 | 4.8856 | 52.4418 | 17.828038 |
| 3 | 291 | 6.9 | 2.715 | 82.8571 | 1.8 | 1.8 | 65.997 | 17.820764 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.8841 | 1.55 | 1.8061 / 33.27 | element 1 |
| 2 | 70.0228 | 7.4863 | 1.437 / 95.1 | element 2 |
| 3 | -2402.5913 | 0.15 | air |  |
| 4 | 80.341 | 5.8476 | 1.59282 / 68.62 | element 3 |
| 5 | 675.7919 | d5 | air |  |
| 6 | 485.6242 | 0.9 | 1.95375 / 32.32 | element 4 |
| 7 | 16.743 | 5.8285 | air |  |
| 8 | -43.1161 | 1 | 1.59201 / 67.02 | element 5, asphere |
| 9 | 64.4976 | 0.2815 | air | asphere |
| 10 | 52.7306 | 5.4828 | 1.75211 / 25.05 | element 6 |
| 11 | -22.5163 | 0.9 | 1.72916 / 54.67 | element 7 |
| 12 | -408.4979 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 30.9666 | 3.4 | 1.54072 / 47.2 | element 8 |
| 15 | -63.5513 | 0.1517 | air |  |
| 16 | 25.0482 | 3.5271 | 1.497 / 81.61 | element 9 |
| 17 | -79.0529 | 0.9 | 2.001 / 29.13 | element 10 |
| 18 | 92.9187 | 2.9833 | air |  |
| 19 | -40.5363 | 2.0695 | 1.69895 / 30.05 | element 11 |
| 20 | -22.8952 | 0.9 | 1.59201 / 67.02 | element 12 |
| 21 | 60.755 | d21 | air | asphere |
| 22 | 24.9347 | 3.5949 | 1.55032 / 75.5 | element 13 |
| 23 | -174.0996 | 0.15 | air |  |
| 24 | 37.023 | 2.8841 | 1.59282 / 68.62 | element 14 |
| 25 | -445.9978 | 0.9 | 2.001 / 29.13 | element 15 |
| 26 | 29.5861 | 0.3434 | air |  |
| 27 | 24.7835 | 4.0436 | 1.59201 / 67.02 | element 16, asphere |
| 28 | -48.7516 | 1.5 | air | asphere |
| 29 | -410.3724 | 2.091 | 1.76182 / 26.61 | element 17 |
| 30 | -54.9954 | 0.9 | 1.59201 / 67.02 | element 18 |
| 31 | 23.038 | d31 | air | asphere |
| 32 | 70.225 | 0.9 | 1.95375 / 32.32 | element 19 |
| 33 | 26.9449 | 0.15 | air |  |
| 34 | 26.0345 | 6.2541 | 1.58144 / 40.89 | element 20 |
| 35 | -194.4494 | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 2.23406E-05 | -5.92061E-07 | 4.90497E-09 | -1.50741E-11 | 0 |
| 9 | 0 | 5.87171E-06 | -5.76131E-07 | 4.84268E-09 | -1.5053E-11 | 0 |
| 21 | 0 | -7.05642E-06 | 5.82547E-09 | 9.78902E-11 | -1.20622E-12 | 0 |
| 27 | 0 | -2.34043E-05 | 2.41225E-08 | 1.51538E-09 | -2.49357E-12 | 0 |
| 28 | 0 | 2.38348E-05 | 9.8437E-08 | 9.01072E-10 | 0 | 0 |
| 31 | 0 | 1.44502E-06 | -2.10702E-07 | 4.22508E-09 | -3.95449E-11 | 1.65036E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 17.8001 | mm | 0.0712 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.14 deg, position 1 | 14.2 | mm | 0.284 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 73.48 | mm | 0.294 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.8001 | mm | 0.0712 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 291 | mm | 1.16 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 17.8001 | mm | 0.145 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
