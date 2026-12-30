# Miniature camera lens, 4 elements, 4.004 mm, f/2.43

- lens: US9268115B2/embodiment-4
- source: US9268115B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.004
- f_number: 2.43
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.004 mm at f/2.43, with a half field of 35.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.07 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... + C14 r¹⁴ in mm at the
  design wavelength of 546.07 nm, first order. A negative C2 focuses. The patent prints B2 to B14 in
  waves; the C here are B times 0.00054607 mm.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4925 | 0.775 | 1.5369 / 56.1 | element 1, asphere |
| 2 | -5.6022 | 0.04 | air | asphere |
| 3 | -5.6025 | 0.285 | 1.61988 / 25.4 | element 2, asphere |
| 4 | 4.1961 | 0.691 | air | asphere |
| 5 | -2.0025 | 0.953 | 1.54647 / 55.8 | element 3, asphere |
| 6 | -0.7678 | 0.128 | air | asphere |
| 7 | -31.7913 | 0.4 | 1.5369 / 56.1 | element 4, asphere |
| 8 | 0.94 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.51872 / 64 |  |
| 10 | infinity | 0.689 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.5007 | 2.4117E-01 | -1.9093E-01 | 1.4486E-01 | -1.1073E-01 | 0 | 0 | 0 |
| 2 | 0 | 1.6752E-01 | -5.4993E-01 | 3.1112E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | 2.7752E-01 | -5.8953E-01 | 2.3311E-01 | 1.7859E-01 | 0 | 0 | 0 |
| 4 | 19.879 | 1.4195E-01 | -1.0296E-01 | -1.5879E-01 | 3.1977E-01 | -1.5331E-01 | 0 | 0 |
| 5 | 3.7062 | 2.179E-02 | -1.5443E-01 | 4.808E-01 | -1.078E+00 | 1.2645E+00 | -7.2125E-01 | 1.0988E-01 |
| 6 | -4.137 | -2.2502E-01 | 1.9512E-01 | -1.6139E-01 | 5.9838E-02 | -1.3734E-02 | 5.8566E-03 | -2.8217E-03 |
| 7 | 0 | -7.2324E-02 | 1.7364E-02 | -1.0476E-03 | -8.7415E-05 | 0 | 0 | 0 |
| 8 | -8.1384 | -9.0489E-02 | 4.1382E-02 | -1.6468E-02 | 4.3533E-03 | -7.4999E-04 | 7.5974E-05 | -3.5192E-06 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.83449E-04 | -1.77489E-02 | 9.40606E-02 | -2.53710E-01 | 4.20316E-01 | -4.07974E-01 | 1.75534E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.0038 | mm | 0.016 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive surface: the unit is not printed. B2 in waves of 546 nm gives the printed f/f_d of all
  embodiments, for example 0.045 in embodiment 2.
- Index line: the text names the e line for the Abbe numbers, and 1.51872 is BK7 at the e line.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text prints the term A12 = -0.15331 once, for surface 3 or 4, without showing the column. With
  it on surface 4 the picture gets sharper, on surface 3 less sharp.
