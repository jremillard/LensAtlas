# Miniature camera lens, 6 elements, 6.71 mm, f/2.8

- lens: US10838172B2/example-8
- source: US10838172B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.71
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly,
device, and image forming method". It has 6 elements and 12 aspheric surfaces. The focal length is
6.71 mm at f/2.8, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4695 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.433 | 0.814 | 1.534 / 55.7 | element 1, asphere |
| 2 | 37.712 | 0.03 | air | asphere |
| 3 | 13.828 | 0.19 | 1.658 / 21.5 | element 2, asphere |
| 4 | 2.735 | 0.344 | air | asphere |
| 5 | 38.298 | 0.235 | 1.534 / 55.7 | element 3, asphere |
| 6 | 64.495 | 0.939 | air | asphere |
| 7 | 12.951 | 0.19 | 1.554 / 50.1 | element 4, asphere |
| 8 | 3.068 | 1.254 | air | asphere |
| 9 | -5.204 | 0.19 | 1.547 / 56.1 | element 5, asphere |
| 10 | 10.468 | 0.063 | air | asphere |
| 11 | 16.421 | 0.772 | 1.658 / 21.5 | element 6, asphere |
| 12 | -284.204 | 0.03 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0322 | 3.9E-03 | -1.03E-04 | 1.01E-02 | -8.75E-03 | 4.43E-03 | 0 | 0 |
| 2 | 0 | 4.78E-02 | 1.73E-02 | -1.09E-01 | 1.97E-01 | -1.45E-01 | 3.81E-02 | 0 |
| 3 | 112 | 3.26E-02 | 3.73E-02 | -1.32E-01 | 2.65E-01 | -2.15E-01 | 6.29E-02 | 0 |
| 4 | 0.697 | 4.4E-02 | -3.62E-02 | 5.18E-01 | -1.57E+00 | 3.03E+00 | -2.98E+00 | 1.24E+00 |
| 5 | -47600 | 4.55E-02 | -2.78E-01 | 9.32E-01 | -1.64E+00 | 1.57E+00 | -6.3E-01 | 0 |
| 6 | -41700 | -4.14E-03 | -4.4E-02 | 1.59E-01 | -2.56E-01 | 2.46E-01 | -1.3E-01 | 0 |
| 7 | 0 | -3.45E-01 | 5.27E-02 | 4.54E-01 | -1.32E+00 | 1.25E+00 | 9.2E-01 | -2.95E+00 |
| 8 | -14.8 | -2.49E-01 | 2.18E-01 | -2.11E-01 | 1.91E-01 | -8.53E-02 | 1.38E-02 | 0 |
| 9 | 4.75 | -1.59E-02 | 9.66E-03 | -3.9E-02 | 2.15E-02 | -4.3E-03 | 3.02E-04 | 0 |
| 10 | -46 | 9.82E-03 | -4.32E-02 | 2.34E-02 | -8.61E-03 | 1.74E-03 | -1.47E-04 | 0 |
| 11 | -50.6 | -7.15E-02 | 5.45E-02 | -2.25E-02 | 5.46E-03 | -7.76E-04 | 6.11E-05 | -2.11E-06 |
| 12 | 0 | -1.9E-01 | 1.6E-01 | -8.87E-02 | 3.43E-02 | -8.96E-03 | 1.53E-03 | -1.62E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 2.34E+00 | -6.52E-01 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 9.63E-06 | -2.44E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.71 | mm | 0.0268 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field were added in the second check from the text of the patent.
