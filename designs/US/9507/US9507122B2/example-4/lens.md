# Miniature camera lens, 4 elements, 3.991 mm, f/2.42

- lens: US9507122B2/example-4
- source: US9507122B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.991
- f_number: 2.42
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 3.991 mm at f/2.42, with a half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.493 | 0.774 | 1.5346 / 56.16 | element 1, stop, asphere, diffractive |
| 2 | -6.097 | 0.038 | air | asphere |
| 3 | -6.097 | 0.285 | 1.6142 / 25.58 | element 2, asphere |
| 4 | 4.195 | 0.691 | air | asphere |
| 5 | -2.002 | 0.959 | 1.5441 / 55.98 | element 3, asphere |
| 6 | -0.765 | 0.125 | air | asphere |
| 7 | -32.81 | 0.4 | 1.5346 / 56.16 | element 4, asphere, diffractive |
| 8 | 0.94 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.694 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.437 | 2.357E-01 | -1.793E-01 | 1.347E-01 | -1.044E-01 | 0 | 0 | 0 |
| 2 | 0 | 1.678E-01 | -5.491E-01 | 3.137E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | 2.774E-01 | -5.891E-01 | 2.4E-01 | 1.715E-01 | 0 | 0 | 0 |
| 4 | 19.93 | 1.42E-01 | -1.029E-01 | -1.59E-01 | 3.186E-01 | -1.543E-01 | 0 | 0 |
| 5 | 3.709 | 2.204E-02 | -1.544E-01 | 4.806E-01 | -1.078E+00 | 1.269E+00 | -7.285E-01 | 1.083E-01 |
| 6 | -4.128 | -2.251E-01 | 1.95E-01 | -1.613E-01 | 5.97E-02 | -1.368E-02 | 5.792E-03 | -2.86E-03 |
| 7 | 0 | -7.235E-02 | 1.735E-02 | -1.051E-03 | -8.817E-05 | 0 | 0 | 0 |
| 8 | -8.168 | -9.065E-02 | 4.141E-02 | -1.646E-02 | 4.353E-03 | -7.5E-04 | 7.598E-05 | -3.518E-06 |

Diffractive surfaces:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.609E-04 | -1.841E-02 | 9.302E-02 | -2.477E-01 | 4.070E-01 | -3.866E-01 | 1.598E-01 |
| 7 | -2.502E-04 | -9.189E-05 | -2.088E-05 | -2.653E-06 | -3.331E-07 | -3.670E-08 | -1.600E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.991 | mm | 0.016 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
