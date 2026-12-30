# Miniature camera lens, 6 elements, 6.75 mm, f/2.8

- lens: US10838172B2/example-5
- source: US10838172B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.75
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly,
device, and image forming method". It has 6 elements and 12 aspheric surfaces. The focal length is
6.75 mm at f/2.8, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3935 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.453 | 0.823 | 1.547 / 56.1 | element 1, asphere |
| 2 | 24.973 | 0.031 | air | asphere |
| 3 | 12.765 | 0.2 | 1.658 / 21.5 | element 2, asphere |
| 4 | 2.754 | 1.384 | air | asphere |
| 5 | -21.5 | 0.2 | 1.547 / 56.1 | element 3, asphere |
| 6 | 5.347 | 0.787 | air | asphere |
| 7 | -5.006 | 0.25 | 1.547 / 56.1 | element 4, asphere |
| 8 | -5.273 | 0.385 | air | asphere |
| 9 | -4.68 | 0.3 | 1.547 / 56.1 | element 5, asphere |
| 10 | 17.873 | 0.03 | air | asphere |
| 11 | 12.618 | 0.68 | 1.658 / 21.5 | element 6, asphere |
| 12 | 174.451 | 0.03 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.011 | 4.07E-03 | -1.92E-03 | 1.53E-02 | -1.4E-02 | 6.76E-03 | 0 | 0 |
| 2 | 0 | 6.16E-02 | -6.21E-02 | 1.04E-01 | -7.2E-02 | 1.76E-02 | 4.68E-04 | 0 |
| 3 | 59.4 | 3.66E-02 | -3.4E-02 | 1.03E-01 | -9.66E-02 | 3.8E-02 | -1.89E-03 | 0 |
| 4 | -0.095 | 3.46E-02 | -1.63E-02 | 4.63E-01 | -1.5E+00 | 2.85E+00 | -2.81E+00 | 1.19E+00 |
| 5 | 0.661 | -2.37E-01 | -2.42E-01 | 1.85E+00 | -4.95E+00 | 6.79E+00 | -4.62E+00 | 1.23E+00 |
| 6 | -9.4 | -2.5E-01 | 3.53E-01 | -4.96E-01 | 4.84E-01 | -2.28E-01 | 3.98E-02 | 0 |
| 7 | 5.47 | -2.17E-05 | 1.55E-06 | 1.13E-07 | 3.03E-08 | 5.04E-09 | 1.44E-09 | 0 |
| 8 | 6.72 | 6.02E-03 | 5.51E-04 | -7.04E-05 | -6.45E-05 | -9.71E-07 | -1.16E-05 | 0 |
| 9 | -15.1 | -3.04E-02 | -1.97E-03 | 6.4E-06 | 1.28E-05 | 7.98E-06 | 2.17E-06 | 0 |
| 10 | 17.7 | -1.63E-02 | -3.71E-04 | -1.54E-03 | 1.81E-04 | 7.14E-06 | -4.36E-06 | 0 |
| 11 | -63.1 | -7.64E-02 | 6.25E-02 | -2.85E-02 | 7.54E-03 | -1.15E-03 | 9.51E-05 | -3.37E-06 |
| 12 | -1.29E+26 | -1.35E-01 | 7.68E-02 | -2.34E-02 | 3.93E-03 | -3.25E-04 | 1.01E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.75 | mm | 0.027 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field were added in the second check from the text of the patent.
- The aspheric table was read again from the text of the patent in the second check: values of
  surface 12 were missing or had been read wrongly.
