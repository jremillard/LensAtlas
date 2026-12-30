# Miniature camera lens, 10 elements, 6.63 mm, f/1.56

- lens: US12761449B2/example-4
- source: US12761449B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 10
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.63
- f_number: 1.56
- half_field_deg: 39.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 10 elements and 16 aspheric surfaces. The focal length is 6.63 mm at f/1.56, with a
half field of 39.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.065 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.11 | 0.36 | 1.497 / 81.6 | element 1, asphere, conic |
| 3 | 3.13 | 0.07 | air | asphere, conic |
| 4 | 2.97 | 1 | 1.543 / 56 | element 2, asphere |
| 5 | 38.96 | 0.08 | air | asphere |
| 6 | 13.85 | 0.26 | 1.64 / 23.5 | element 3, asphere |
| 7 | 4.52 | 0.13 | air | asphere |
| 8 | 5.21 | 0.51 | 1.497 / 81.6 | element 4, asphere |
| 9 | 9.95 | 0.37 | air | asphere |
| 10 | -12.36 | 0.3 | 1.671 / 19.4 | element 5, asphere |
| 11 | -11.97 | 0.25 | air | asphere |
| 12 | 32 | 0.24 | 1.671 / 19.4 | element 6, asphere |
| 13 | 16.93 | 0.25 | air | asphere, conic |
| 14 | 316.51 | 0.51 | 1.543 / 56 | element 7, asphere |
| 15 | 22.2 | 0.21 | air | asphere |
| 16 | -7.18 | 0.33 | 1.615 / 25.9 | element 8, asphere |
| 17 | -8.28 | 0.11 | air | asphere |
| 18 | 2.33 | 0.45 | 1.543 / 56 | element 9, asphere |
| 19 | 4.55 | 1.44 | air | asphere |
| 20 | 34.29 | 0.42 | 1.535 / 56 | element 10, asphere |
| 21 | 3.47 | 0.5 | air | asphere |
| 22 | infinity | 0.21 | 1.516 / 64.2 |  |
| 23 | infinity | 0.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.2 | 1.3E-02 | -6.5E-03 | 4.7E-03 | -3.2E-03 | 1.2E-03 | -2.7E-04 | 0 |
| 3 | -11 | 1.1E-02 | -2.3E-02 | 2.5E-02 | -1.8E-02 | 8.7E-03 | -2.7E-03 | 0 |
| 4 | -4.8 | -4.5E-03 | 5.8E-03 | -3.2E-03 | 1.2E-03 | 2.7E-04 | -3.5E-04 | 0 |
| 5 | 99 | 6E-03 | -3.1E-02 | 3.6E-02 | -2.4E-02 | 9.9E-03 | -2.7E-03 | 0 |
| 6 | 23 | 1.3E-02 | -6.3E-02 | 9.4E-02 | -7.8E-02 | 4.1E-02 | -1.4E-02 | 0 |
| 7 | 4.6 | -4.8E-03 | -2.5E-02 | 3.8E-02 | -2.8E-02 | 1.1E-02 | -1.9E-03 | 0 |
| 8 | -5.6 | 4.8E-03 | -3.4E-02 | 7E-02 | -8.1E-02 | 5.6E-02 | -2.4E-02 | -1E-03 |
| 9 | -26 | -9.5E-03 | 3.3E-02 | -6.7E-02 | 8E-02 | -5.7E-02 | 2.5E-02 | 1E-03 |
| 10 | 11 | 6.5E-03 | -3.2E-02 | 5.4E-02 | -5.3E-02 | 3.3E-02 | -1.3E-02 | 0 |
| 11 | 10 | 7E-03 | -2E-02 | 4E-02 | -3E-02 | 1E-02 | -3E-03 | 0 |
| 12 | 57 | -2.1E-02 | -1.1E-02 | 1.2E-02 | -1.1E-02 | 8.2E-03 | -5.1E-03 | 0 |
| 13 | -64 | -2.9E-02 | -4.1E-02 | 1.1E-01 | -1.2E-01 | 8.2E-02 | -3.2E-02 | -1E-03 |
| 14 | -3000 | -7.3E-02 | -1.1E-02 | 1.2E-01 | -1.5E-01 | 1E-01 | -3.7E-02 | -1E-03 |
| 15 | 51 | -1.2E-01 | 1.1E-01 | -7.8E-02 | 3.6E-02 | -1.1E-02 | 2.2E-03 | 0 |
| 16 | 4.4 | -7.7E-03 | 7.5E-02 | -9E-02 | 5.2E-02 | -1.7E-02 | 3.6E-03 | 0 |
| 17 | 1 | -1E-03 | 9E-03 | -9E-03 | 4E-03 | -1E-03 | 2E-04 | 0 |
| 18 | -6.9 | 8.2E-03 | -2.4E-02 | 1.4E-02 | -5.1E-03 | 1.1E-03 | -1.4E-04 | 0 |
| 19 | -15 | 2.4E-02 | -1.9E-02 | 7.1E-03 | -1.8E-03 | 2.9E-04 | -3E-05 | 0 |
| 20 | 35 | -5.6E-02 | 1.2E-02 | -1.3E-03 | 5.8E-05 | 1.7E-06 | -3.3E-07 | 0 |
| 21 | -7 | -4E-02 | 9E-03 | -1E-03 | 1E-04 | -9E-06 | 4E-07 | 0 |

| surface | A18 |
|---|---|
| 8 | -1E-03 |
| 9 | 1E-03 |
| 13 | -1E-03 |
| 14 | -1E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.63 | mm | 0.0265 | printed | text of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A16 and higher with three decimals only (0.000 or 0.001), and the others with
  two digits. That is too coarse for real rays: they do not meet in a point. The first-order values
  are not affected.
