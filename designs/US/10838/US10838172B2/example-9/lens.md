# Miniature camera lens, 7 elements, 6.71 mm, f/2.8

- lens: US10838172B2/example-9
- source: US10838172B2
- example: Example 9, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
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
device, and image forming method". It has 7 elements and 12 aspheric surfaces. The focal length is
6.71 mm at f/2.8, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.146 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.451 | 0.814 | 1.547 / 56.1 | element 1, asphere |
| 2 | 27.926 | 0.04 | air | asphere |
| 3 | 13.68 | 0.2 | 1.658 / 21.5 | element 2, asphere |
| 4 | 2.845 | 0.9 | air | asphere |
| 5 | 49.635 | 0.2 | 1.547 / 56.1 | element 3 |
| 6 | 21.092 | 0.292 | air |  |
| 7 | 72.529 | 0.2 | 1.547 / 56.1 | element 4, asphere |
| 8 | 4.488 | 0.802 | air | asphere |
| 9 | -4.922 | 0.2 | 1.547 / 56.1 | element 5, asphere |
| 10 | -5.156 | 0.439 | air | asphere |
| 11 | -3.902 | 0.3 | 1.547 / 56.1 | element 6, asphere |
| 12 | 1070.618 | 0.03 | air | asphere |
| 13 | 58.423 | 0.653 | 1.658 / 21.5 | element 7, asphere |
| 14 | -47.614 | 0.03 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0108 | 4.01E-03 | -1.95E-03 | 1.53E-02 | -1.39E-02 | 6.89E-03 | 0 | 0 |
| 2 | 0 | 6.12E-02 | -6.25E-02 | 1.03E-01 | -7.24E-02 | 1.75E-02 | 4.68E-04 | 0 |
| 3 | 59.5 | 3.66E-02 | -3.39E-02 | 1.03E-01 | -9.71E-02 | 3.8E-02 | -1.89E-03 | 0 |
| 4 | -0.252 | 3.36E-02 | -1.73E-02 | 4.63E-01 | -1.5E+00 | 2.85E+00 | -2.81E+00 | 1.19E+00 |
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 7 | -127000 | -2.35E-01 | -2.43E-01 | 1.84E+00 | -4.95E+00 | 6.79E+00 | -4.62E+00 | 1.23E+00 |
| 8 | -6.59 | -2.48E-01 | 3.54E-01 | -4.97E-01 | 4.83E-01 | -2.28E-01 | 3.98E-02 | 0 |
| 9 | 5.38 | -1.94E-03 | 7.66E-05 | 4.23E-05 | 1.47E-05 | 4.91E-06 | 1.74E-06 | 0 |
| 10 | 6.78 | 6.78E-03 | 8.09E-04 | -6.98E-05 | -8.51E-05 | -8.57E-06 | -1.35E-05 | 0 |
| 11 | -10.2 | -3.1E-02 | -2.03E-03 | -1.36E-07 | 1.23E-05 | 8.09E-06 | 2.23E-06 | 0 |
| 12 | -4720 | -1.62E-02 | -5.46E-04 | -1.58E-03 | 1.83E-04 | 7.26E-06 | -4.43E-06 | 0 |
| 13 | 492 | -7.54E-02 | 6.25E-02 | -2.85E-02 | 7.54E-03 | -1.15E-03 | 9.51E-05 | -3.38E-06 |
| 14 | -1.29E+26 | -1.36E-01 | 7.68E-02 | -2.34E-02 | 3.93E-03 | -3.25E-04 | 1.01E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.71 | mm | 0.0268 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number and the field were added in the second check from the text of the patent.
- The aspheric table was read again from the text of the patent in the second check: values of
  surface 14 were missing or had been read wrongly.
