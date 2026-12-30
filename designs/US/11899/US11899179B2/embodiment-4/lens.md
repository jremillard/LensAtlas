# Miniature camera lens, 6 elements, 4.08 mm, f/3

- lens: US11899179B2/embodiment-4
- source: US11899179B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 3
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.08 mm at f/3, with a
half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.2493 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.3224 | 2.558 | 1.54 / 55.6 | element 1, asphere |
| 2 | 4.0336 | 3.7542 | air | asphere |
| 3 | 4.4018 | 1.5475 | 1.65 / 23.5 | element 2, asphere |
| 4 | 4.9345 | 1.1912 | air | asphere |
| 5 | 11.7877 | 2.0504 | 1.55 / 56.1 | element 3, asphere |
| 6 | -7.2568 | 0.7715 | air | asphere |
| 7 | 10.4954 | 2.6521 | 1.51 / 68 | element 4, asphere |
| 8 | -4.214 | 0.05 | air | asphere |
| 9 | -4.1262 | 0.8 | 1.67 / 20.3 | element 5, asphere |
| 10 | -19.5362 | 1.2628 | air | asphere |
| 11 | 4.107 | 2.8363 | 1.54 / 55.6 | element 6, asphere |
| 12 | 4.3959 | 0.7945 | air | asphere |
| 13 | infinity | 0.3 | 1.52 / 64.2 |  |
| 14 | infinity | 1.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90.9472 | 0.00094506 | -3.2852e-05 | 7.0288e-07 | -9.1808e-09 | 7.1883e-11 | -3.1158e-13 | 5.7654e-16 |
| 2 | -0.8441 | 0.0038066 | -0.00021252 | 4.2955e-05 | -5.636e-06 | 3.7487e-07 | -8.6589e-09 | 1.6045e-11 |
| 3 | 0.9651 | 0.0014136 | 0.00028679 | -9.6595e-05 | 3.3498e-05 | -6.4579e-06 | 7.5206e-07 | -4.443e-08 |
| 4 | -0.5391 | 0.011887 | 0.0012398 | 0.00029969 | -0.00020588 | 0.00015928 | -4.5209e-05 | 4.7006e-06 |
| 5 | 25.9744 | 0.00055911 | 0.0051932 | -0.01079 | 0.012795 | -0.0082466 | 0.0027072 | -0.00035045 |
| 6 | -1.4279 | -0.004031 | 0.0011525 | -0.00035377 | 9.0504e-05 | -9.7804e-06 | 1.889e-07 | 8.3816e-08 |
| 7 | 0.8259 | -0.0043623 | 0.00095241 | -0.00015486 | 1.8924e-05 | -1.7454e-06 | 1.0931e-07 | -3.3404e-09 |
| 8 | -0.0093 | -0.011761 | 0.0033769 | -0.00051454 | 2.8714e-05 | 9.0684e-07 | -1.6476e-07 | 4.9533e-09 |
| 9 | -2.0868 | -0.0078053 | 0.002148 | -0.00038418 | 3.9352e-06 | 3.8954e-06 | -3.6354e-07 | 1.1212e-08 |
| 10 | -73.2634 | -0.0055604 | 0.0017178 | -0.00031075 | 3.0369e-05 | -1.6766e-06 | 4.9781e-08 | -6.1178e-10 |
| 11 | -0.7297 | -0.014559 | 0.0013501 | -0.00010958 | 5.902e-06 | -1.9044e-07 | 3.3056e-09 | -2.3628e-11 |
| 12 | -0.6597 | -0.011035 | 0.00092674 | -5.8152e-05 | 2.1984e-06 | -4.902e-08 | 5.8159e-10 | -2.8287e-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
