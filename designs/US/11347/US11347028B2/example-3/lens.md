# Miniature camera lens, 6 elements, 3.719 mm, f/1.683

- lens: US11347028B2/example-3
- source: US11347028B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.719
- f_number: 1.683
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.719 mm at f/1.683, with a
half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.683 (focal length divided by entrance pupil diameter).
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5129 | 0.6857 | 1.546 / 56.11 | element 1, asphere |
| 2 | 32.1803 | 0.0277 | air | asphere |
| 3 | 5.7630 | 0.25 | 1.667 / 20.35 | element 2, asphere |
| 4 | 2.3179 | 0.3066 | air | asphere |
| 5 | 9.0802 | 0.338 | 1.546 / 56.11 | element 3, asphere |
| 6 | 231.4954 | 0.2541 | air | asphere |
| 7 | -45.5701 | 0.27 | 1.644 / 23.52 | element 4, asphere |
| 8 | 20.3492 | 0.1881 | air | asphere |
| 9 | -427.3125 | 0.4901 | 1.644 / 23.52 | element 5, asphere |
| 10 | 16.1114 | 0.025 | air | asphere |
| 11 | 1.4156 | 0.6237 | 1.536 / 55.66 | element 6, asphere |
| 12 | 1.2832 | 0.1911 | air | asphere |
| 13 | infinity | 0.21 | 1.518 / 64.17 | filter or cover glass |
| 14 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.41 | -2E-03 | 4.7E-02 | -9.3E-02 | 9.3E-02 | -5.6E-02 | 8E-03 | 9E-03 | -7E-03 |
| 2 | 0.996 | 1E-03 | -4.4E-02 | 5.7E-02 | 1.3E-02 | -8.9E-02 | 1.6E-02 | 4.5E-02 | -2.1E-02 |
| 3 | 0.202 | -2.3E-02 | 0 | 5E-02 | 2.2E-02 | -5E-02 | -2.6E-02 | 5E-02 | -1.3E-02 |
| 4 | -0.694 | 0 | -1.4E-02 | 6.2E-02 | 6.2E-02 | -3.6E-02 | -6.2E-02 | -6.2E-02 | 1.85E-01 |
| 5 | -0.995 | -1.3E-02 | -1.71E-01 | 2.04E-01 | -2.08E-01 | 5.2E-02 | 5.3E-02 | 5.3E-02 | 3.1E-02 |
| 6 | 1 | -2E-03 | 1.45E-01 | -1.638E+00 | 5.718E+00 | -1.1903E+01 | 1.4581E+01 | -9.667E+00 | 2.707E+00 |
| 7 | 0.453 | -2.1E-02 | -6E-03 | 0 | -5E-02 | 1.6E-02 | -4.8E-02 | 4.6E-02 | -1.1E-02 |
| 8 | -0.291 | 5.2E-02 | -4.21E-01 | 6.66E-01 | -5.31E-01 | 1.59E-01 | 4.2E-02 | -3.7E-02 | 6E-03 |
| 9 | 41.061 | 3.93E-01 | -9.54E-01 | 1.1E+00 | -8.8E-01 | 4.13E-01 | -8.5E-02 | 0 | 2E-03 |
| 10 | -49.945 | 8.8E-02 | -6.9E-02 | -9.2E-02 | 1.32E-01 | -8.1E-02 | 2.9E-02 | -6E-03 | 0 |
| 11 | -2.001 | -4.96E-01 | 4.5E-01 | -3.08E-01 | 1.5E-01 | -4.4E-02 | 8E-03 | -1E-03 | 0 |
| 12 | -0.832 | -3.97E-01 | 2.71E-01 | -1.62E-01 | 7E-02 | -1.9E-02 | 3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.719 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 5 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- Stop: the patent says that the stop is between the second and the third lens and prints no
  distance. It is taken at the first surface of the third lens.
