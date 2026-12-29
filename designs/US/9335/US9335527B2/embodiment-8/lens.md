# Camera lens, 9 elements, 4.609 mm, f/3.38

- lens: US9335527B2/embodiment-8
- source: US9335527B2
- example: Embodiment 8, TABLE-US-00029 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.609
- f_number: 3.38
- half_field_deg: 41.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and electronic apparatus
including the same". It has 9 elements and 7 aspheric surfaces. The focal length is 4.609 mm at
f/3.38, with a half field of 41.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.9288 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.5409 | 0.5 | 1.92286 / 20.88 | element 1 |
| 2 | 13.0148 | 2.545 | 1.61738 / 63.71 | element 2 |
| 3 | -138.4737 | 0.493 | air | asphere |
| 4 | -60.2075 | 0.4 | 1.8061 / 40.73 | element 3 |
| 5 | 5.3216 | 2.042 | air |  |
| 6 | -310.7674 | 0.5951 | 1.5147 / 63.78 | element 4, asphere |
| 7 | 8.1927 | 0.1 | air | asphere |
| 8 | 8.1309 | 1.2264 | 2.1042 / 17.02 | element 5 |
| 9 | 14.4664 | 11.458 | air |  |
| 10 | 4.4841 | 1.606 | 1.589 / 61.05 | element 6, asphere |
| 11 | -12.592 | 0.1 | air | asphere |
| 12 | 5.017 | 0.9431 | 1.6258 / 35.74 | element 7 |
| 13 | 54.4772 | 0.35 | 1.805 / 25.45 | element 8 |
| 14 | 3.1378 | 4.177 | air |  |
| 15 | 32.3776 | 1.7196 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -12.6369 | 3.781 | air | asphere |
| 17 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.3 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.5E-05 | 1.49E-08 | -3.76E-10 | 0 |
| 6 | 10 | -2.36E-03 | 1.3E-04 | -2.86E-06 | 5.26E-08 |
| 7 | 0.113715 | -2.7E-03 | 1.57E-04 | -3.79E-06 | 5.6E-08 |
| 10 | -0.59372 | -3.2E-04 | -9.92E-06 | 1.23E-05 | -1.17E-06 |
| 11 | -9.68409 | 2.46E-04 | 7.71E-06 | 1.12E-05 | -9.04E-07 |
| 15 | -10 | 1.22E-03 | -1.42E-04 | 8.26E-06 | -1.72E-07 |
| 16 | -0.62022 | 1.87E-03 | -2.11E-04 | 1.12E-05 | -2.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6094 | mm | 0.0184 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
