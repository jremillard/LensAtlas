# Miniature camera lens, 4 elements, 3.822 mm, f/2.42

- lens: US9507122B2/example-1
- source: US9507122B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.822
- f_number: 2.42
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.822 mm at f/2.42, with a half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength of 520 nm, first order. At another wavelength λ the path
  is that times λ / 520 nm. A negative C2 focuses. The patent numbers the terms B1 to B7.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.575 | 0.752 | 1.5346 / 56.16 | element 1, stop, asphere |
| 2 | -6.128 | 0.051 | air | asphere |
| 3 | -7.936 | 0.364 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 3.836 | 0.672 | air | asphere |
| 5 | -2.409 | 1.013 | 1.5441 / 55.98 | element 3, asphere, diffractive |
| 6 | -0.765 | 0.117 | air | asphere |
| 7 | -31 | 0.446 | 1.5346 / 56.16 | element 4, asphere, diffractive |
| 8 | 0.892 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.551 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.93 | 1.548E-01 | -1.212E-01 | 1.258E-01 | -1.259E-01 | 0 | 0 | 0 |
| 2 | 0 | 1.073E-01 | -4.602E-01 | 2.458E-01 | 0 | 0 | 0 | 0 |
| 3 | 46.95 | 1.763E-01 | -4.775E-01 | 2.337E-01 | 5.278E-02 | 5.677E-02 | 0 | 0 |
| 4 | 8.289 | 1.026E-01 | -1.212E-01 | 4.800E-02 | 5.008E-02 | -3.323E-02 | 0 | 0 |
| 5 | 5.631 | -7.555E-02 | 3.046E-03 | 6.345E-01 | -2.189E+00 | 2.602E+00 | -1.025E+00 | -6.615E-02 |
| 6 | -4.018 | -2.697E-01 | 2.510E-01 | -2.247E-01 | 9.410E-02 | -6.194E-03 | -1.040E-02 | 2.331E-03 |
| 7 | 0 | -1.170E-01 | 5.431E-02 | -1.031E-02 | 6.847E-04 | 0 | 0 | 0 |
| 8 | -6.902 | -9.987E-02 | 4.970E-02 | -1.932E-02 | 4.975E-03 | -8.259E-04 | 7.950E-05 | -3.466E-06 |

Diffractive surfaces:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 5 | 1.685E-03 | -3.994E-02 | 1.256E-01 | -3.591E-02 | -4.733E-01 | 7.989E-01 | -3.893E-01 |
| 7 | -7.741E-04 | 5.822E-04 | -1.552E-04 | 1.669E-05 | -3.889E-06 | -1.778E-06 | 4.986E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.822 | mm | 0.0153 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The diffractive surface has power. A calculation that leaves it out gives other values for `f`.
