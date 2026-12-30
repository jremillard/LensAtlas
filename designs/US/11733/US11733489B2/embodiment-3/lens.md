# Miniature camera lens, 5 elements, 4.3 mm, f/2.1

- lens: US11733489B2/embodiment-3
- source: US11733489B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.3
- f_number: 2.1
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece infrared single
wavelength lens system". It has 5 elements and 8 aspheric surfaces. The focal length is 4.3 mm at
f/2.1, with a half field of 38.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.207 | 0.455 | 1.53 / 55.6 | element 1, asphere |
| 2 | 1.374 | 1.554 | air | asphere |
| 3 | infinity | 0.036 | air | stop |
| 4 | 7.467 | 1.683 | 1.53 / 55.6 | element 2, asphere |
| 5 | -2.072 | 0.029 | air | asphere |
| 6 | 8.748 | 1.081 | 1.64 / 22.5 | element 3, asphere |
| 7 | 2.01 | 0.273 | air | asphere |
| 8 | 8.786 | 1.615 | 1.73 / 54.7 | element 4 |
| 9 | -4.518 | 0.11 | air |  |
| 10 | -114.808 | 0.781 | 1.64 / 22.5 | element 5, asphere |
| 11 | 43.978 | 1.251 | air | asphere |
| 12 | infinity | 0.7 | 1.52 / 64.2 |  |
| 13 | infinity | 2.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.47733 | -0.0014453 | -0.0025932 | -0.00014082 | 6.4989e-05 | 7.928e-06 | -4.3786e-06 | 3.3485e-07 |
| 2 | -0.44302 | 0.014125 | 0.0086994 | -0.009438 | 0.002929 | 0.0017388 | -0.0013928 | 0.00029323 |
| 4 | 10.497 | 0.0094637 | -0.014951 | 0.015707 | -0.010482 | 0.0037524 | -0.00068295 | 4.8273e-05 |
| 5 | -0.57719 | 0.042927 | -0.024226 | 0.0094502 | -0.0026687 | 0.00034672 | 1.1906e-05 | -5.5666e-06 |
| 6 | 15.179 | -0.018467 | -0.0021777 | 0.0026153 | -0.0017587 | 0.00053034 | -8.1041e-05 | 5.4968e-06 |
| 7 | -4.44 | -0.035807 | 0.016064 | -0.0055898 | 0.00062929 | 0.0001975 | -7.0713e-05 | 6.6981e-06 |
| 10 | -502.71 | -0.026327 | -0.0010701 | -0.00050863 | 0.00011279 | 1.5002e-05 | 2.4131e-06 | -6.3361e-07 |
| 11 | 241.51 | -0.0089119 | -0.0013679 | 0.00059375 | -4.791e-05 | 1.6501e-05 | -3.7389e-06 | 3.0013e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.018 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
