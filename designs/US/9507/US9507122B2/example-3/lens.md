# Miniature camera lens, 4 elements, 3.962 mm, f/2.45

- lens: US9507122B2/example-3
- source: US9507122B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.962
- f_number: 2.45
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.962 mm at f/2.45, with a half field of 36 degrees.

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
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.495 | 0.618 | 1.5346 / 56.16 | element 1, stop, asphere |
| 2 | -40.197 | 0.061 | air | asphere, diffractive |
| 3 | -40.614 | 0.334 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 3.61 | 0.704 | air | asphere |
| 5 | -2.263 | 0.997 | 1.5346 / 56.16 | element 3, asphere |
| 6 | -0.788 | 0.173 | air | asphere |
| 7 | -40 | 0.341 | 1.5346 / 56.16 | element 4, asphere, diffractive |
| 8 | 0.96 | 0.409 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.246 | 5.190E-02 | -5.769E-02 | 1.369E-01 | -1.667E-01 | 0 | 0 | 0 |
| 2 | 99 | 1.504E-01 | -4.854E-01 | 2.300E-01 | -1.748E-02 | 0 | 0 | 0 |
| 3 | 0 | 2.021E-01 | -3.785E-01 | -6.200E-03 | 2.245E-01 | 0 | 0 | 0 |
| 4 | 12.72 | 1.382E-01 | -1.324E-01 | 1.440E-02 | 7.790E-02 | -1.181E-02 | 0 | 0 |
| 5 | 3.913 | -2.949E-02 | 3.568E-01 | -1.602E+00 | 3.696E+00 | -4.773E+00 | 3.296E+00 | -9.591E-01 |
| 6 | -3.918 | -1.669E-01 | 1.800E-01 | -2.701E-01 | 2.619E-01 | -1.513E-01 | 4.793E-02 | -6.666E-03 |
| 7 | -98.88 | -1.488E-02 | -1.006E-01 | 1.052E-01 | -5.095E-02 | 1.349E-02 | -1.872E-03 | 1.063E-04 |
| 8 | -7.348 | -9.168E-02 | 3.417E-02 | -1.124E-02 | 2.918E-03 | -5.913E-04 | 7.393E-05 | -3.994E-06 |

Diffractive surfaces:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.162E-03 | -1.611E-02 | 5.490E-02 | -2.602E-02 | -1.147E-01 | 1.940E-01 | -9.530E-02 |
| 7 | -2.863E-03 | 3.295E-03 | -1.547E-03 | 1.568E-04 | 3.811E-05 | 8.808E-09 | -1.772E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.962 | mm | 0.0158 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The diffractive surface has power. A calculation that leaves it out gives other values for `f`.
