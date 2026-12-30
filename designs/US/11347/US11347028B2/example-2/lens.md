# Miniature camera lens, 6 elements, 3.681 mm, f/1.689

- lens: US11347028B2/example-2
- source: US11347028B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.681
- f_number: 1.689
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.681 mm at f/1.689, with a
half field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.689 (focal length divided by entrance pupil diameter).
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5231 | 0.6814 | 1.546 / 56.11 | element 1, asphere |
| 2 | 57.5948 | 0.025 | air | asphere |
| 3 | 5.6996 | 0.24 | 1.667 / 20.35 | element 2, asphere |
| 4 | 2.3921 | 0.3236 | air | asphere |
| 5 | 19.5991 | 0.3733 | 1.546 / 56.11 | element 3, asphere |
| 6 | -15.2153 | 0.2096 | air | asphere |
| 7 | -20.7675 | 0.27 | 1.656 / 21.53 | element 4, asphere |
| 8 | 14.4658 | 0.1645 | air | asphere |
| 9 | 352.6032 | 0.5212 | 1.644 / 23.52 | element 5, asphere |
| 10 | 60.2537 | 0.025 | air | asphere |
| 11 | 1.4487 | 0.6191 | 1.536 / 55.66 | element 6, asphere |
| 12 | 1.2505 | 0.1973 | air | asphere |
| 13 | infinity | 0.21 | 1.518 / 64.17 | filter or cover glass |
| 14 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.455 | -2E-03 | 4.6E-02 | -9.3E-02 | 8.5E-02 | -4E-02 | -3E-03 | 9E-03 | -5E-03 |
| 2 | 0.762 | -1.2E-02 | -1.3E-02 | 7.5E-02 | -9.5E-02 | -3.1E-02 | 8.8E-02 | -3.6E-02 | 1E-03 |
| 3 | 0.721 | -3.7E-02 | 4.1E-02 | 4.4E-02 | -3.1E-02 | -5E-02 | 2.9E-02 | 5E-02 | -3.3E-02 |
| 4 | -0.994 | -5E-03 | -9E-03 | 6.2E-02 | 5E-02 | -4.9E-02 | -6.2E-02 | -6.2E-02 | 2.12E-01 |
| 5 | -0.995 | -2E-02 | -1.55E-01 | 2.32E-01 | -3.1E-01 | 1.4E-01 | 5.3E-02 | 5.3E-02 | 2.5E-02 |
| 6 | 1 | -2.5E-02 | 3.39E-01 | -2.561E+00 | 8.395E+00 | -1.6736E+01 | 1.9845E+01 | -1.2853E+01 | 3.541E+00 |
| 7 | 0.453 | -4.4E-02 | 5E-03 | -1.2E-02 | -5E-02 | -5E-02 | 4.6E-02 | -3E-03 | -1E-03 |
| 8 | -0.291 | 5.9E-02 | -5.3E-01 | 9.37E-01 | -9.06E-01 | 4.43E-01 | -6.9E-02 | -1.7E-02 | 5E-03 |
| 9 | 42.178 | 4.06E-01 | -9.77E-01 | 1.1E+00 | -8E-01 | 3E-01 | -2E-02 | -1.7E-02 | 3E-03 |
| 10 | -49.952 | 1.2E-01 | -1E-01 | -6.3E-02 | 1.18E-01 | -7.8E-02 | 2.9E-02 | -6E-03 | 0 |
| 11 | -2.056 | -4.64E-01 | 3.86E-01 | -2.59E-01 | 1.3E-01 | -3.9E-02 | 7E-03 | -1E-03 | 0 |
| 12 | -0.828 | -4.06E-01 | 2.78E-01 | -1.68E-01 | 7E-02 | -1.9E-02 | 3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.681 | mm | 0.0147 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 2.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Stop: the patent says that the stop is between the second and the third lens and prints no
  distance. It is taken at the first surface of the third lens.
