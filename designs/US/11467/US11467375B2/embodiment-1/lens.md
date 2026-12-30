# Miniature camera lens, 7 elements, 4.925 mm, f/1.55

- lens: US11467375B2/embodiment-1
- source: US11467375B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.925
- f_number: 1.55
- half_field_deg: 38.54
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 4.925 mm at f/1.55, with a half field
of 38.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.552 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.421 | 0.779 | 1.7251 / 56.33 | element 1, asphere |
| 2 | 4.028 | 0.03 | air | asphere |
| 3 | 3.18 | 0.316 | 2.0892 / 17.74 | element 2, asphere |
| 4 | 2.99 | 0.607 | air | asphere |
| 5 | 27.701 | 0.344 | 1.6667 / 20.53 | element 3, asphere |
| 6 | 7.459 | 0.062 | air | asphere |
| 7 | 13.418 | 0.679 | 1.5462 / 55.82 | element 4, asphere |
| 8 | -16.735 | 0.308 | air | asphere |
| 9 | 4.589 | 0.352 | 1.6407 / 23.82 | element 5, asphere |
| 10 | 2.602 | 0.065 | air | asphere |
| 11 | 2.372 | 0.438 | 1.5462 / 55.82 | element 6, asphere |
| 12 | 7.321 | 0.215 | air | asphere |
| 13 | 2.264 | 0.792 | 1.5363 / 55.69 | element 7, asphere |
| 14 | 1.698 | 0.535 | air | asphere |
| 15 | infinity | 0.21 | 1.5183 / 64.17 |  |
| 16 | infinity | 0.568 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.6533 | -0.0051316 | -0.0031938 | -6.0935E-04 | 9.9028E-04 | -7.3589E-04 | 1.9009E-04 | -2.4179E-05 |
| 2 | -40.767 | -0.031892 | 0.036678 | -0.019328 | 0.0055828 | -0.0013738 | 3.6514E-04 | -4.8173E-05 |
| 3 | 2.2155 | -0.07345 | 0.058697 | -0.032253 | 0.011666 | -0.0043708 | 0.0013983 | -1.6461E-04 |
| 4 | 3.7363 | -0.003617 | -0.033403 | 0.069243 | -0.098475 | 0.075052 | -0.031323 | 0.005351 |
| 5 | 242.14 | -0.070319 | 0.067301 | -0.15923 | 0.17898 | -0.11671 | 0.038419 | -0.0040598 |
| 6 | -164.24 | -0.059292 | 0.1022 | -0.1975 | 0.18155 | -0.09932 | 0.03199 | -0.0043265 |
| 7 | -35.52 | -0.059755 | 0.093624 | -0.11317 | 0.067436 | -0.018819 | 0.0022673 | -6.7963E-05 |
| 8 | 20.699 | -0.067235 | 0.039142 | -0.030434 | 0.011264 | 6.097E-04 | -0.0015686 | 2.9936E-04 |
| 9 | -255.48 | -0.016053 | -0.012912 | 0.039181 | -0.042068 | 0.018804 | -0.0039145 | 3.1549E-04 |
| 10 | -56.681 | -0.10714 | 0.055175 | 0.01521 | -0.032562 | 0.014381 | -0.0026898 | 1.8702E-04 |
| 11 | -10.104 | 0.022388 | -0.10515 | 0.090302 | -0.041266 | 0.0098108 | -0.001159 | 5.5036E-05 |
| 12 | -437.98 | 0.079833 | -0.12749 | 0.075811 | -0.025284 | 0.0047348 | -4.5796E-04 | 1.7781E-05 |
| 13 | -28.177 | -0.15058 | 0.047543 | -0.0050447 | -1.8111E-04 | 8.6984E-05 | -7.0414E-06 | 1.8339E-07 |
| 14 | -6.2696 | -0.085115 | 0.034777 | -0.0082939 | 0.0011671 | -9.6559E-05 | 4.3987E-06 | -8.6453E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.925 | mm | 0.0197 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent.
