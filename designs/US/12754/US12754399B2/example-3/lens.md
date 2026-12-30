# Miniature camera lens, 6 elements, 2.33 mm, f/2.5

- lens: US12754399B2/example-3
- source: US12754399B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.33
- f_number: 2.5
- half_field_deg: 52.14
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Imaging optical system and image
pickup apparatus having the same". It has 6 elements and 12 aspheric surfaces. The focal length is
2.33 mm at f/2.5, with a half field of 52.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: 0.28 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 52.14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.43 | 0.4 | 1.535 / 56 | element 1, asphere |
| 2 | 2.174 | 0.56 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 14.127 | 0.66 | 1.535 / 56 | element 2, asphere |
| 5 | -3.479 | 0.12 | air | asphere |
| 6 | 5.019 | 0.91 | 1.535 / 56 | element 3, asphere |
| 7 | -2.361 | 0.11 | air | asphere |
| 8 | -1.457 | 0.4 | 1.6707 / 19.3 | element 4, asphere |
| 9 | -3.015 | 0.1 | air | asphere |
| 10 | 4.462 | 0.81 | 1.535 / 56 | element 5, asphere |
| 11 | -2.257 | 0.09 | air | asphere |
| 12 | 1.4 | 0.5 | 1.6707 / 19.3 | element 6, asphere |
| 13 | 0.849 | 0.72 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 | diffractive |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -37.2021 | 2.52858E-01 | -2.5761E-01 | 3.23789E-01 | -2.85442E-01 | 1.57126E-01 | -4.41254E-02 | 3.72864E-03 |
| 2 | 2.88135 | 3.98563E-01 | -4.23396E-01 | 6.89592E-01 | 1.58942E+00 | -8.42291E+00 | 1.49105E+01 | -9.39537E+00 |
| 4 | 0 | -1.88163E-02 | 5.88929E-02 | -3.59062E-01 | 3.48112E-01 | 0 | 0 | 0 |
| 5 | 0 | -1.23712E-01 | 1.00415E-01 | -1.35266E-01 | 1.52765E-01 | -1.11587E-01 | 0 | 0 |
| 6 | 0 | -1.04125E-01 | 7.39184E-02 | -4.58902E-02 | 2.90998E-02 | -7.76881E-03 | 0 | 0 |
| 7 | 0 | 6.98768E-02 | -2.51434E-01 | 1.44386E-01 | -2.27035E-02 | 0 | 0 | 0 |
| 8 | 0 | 3.4396E-01 | -2.8816E-01 | 1.64638E-01 | -4.44706E-02 | 5.28482E-03 | 0 | 0 |
| 9 | 0 | 1.19248E-01 | -2.42456E-02 | -2.70298E-03 | 2.28E-03 | -3.77003E-04 | 0 | 0 |
| 10 | 0 | 5.33684E-02 | -3.98652E-02 | 9.60901E-03 | -1.54167E-03 | 0 | 0 | 0 |
| 11 | 0 | 1.80297E-01 | -5.20218E-02 | 7.19376E-03 | -4.36277E-04 | 0 | 0 | 0 |
| 12 | -0.938278 | -1.84025E-01 | 3.24158E-02 | -4.27734E-03 | 3.23634E-04 | 0 | 0 | 0 |
| 13 | -2.76835 | -9.81714E-02 | 3.21162E-02 | -7.34394E-03 | 1.04738E-03 | -8.68086E-05 | 3.14568E-06 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 14 | 9.57493E-03 | -6.02019E-03 | 1.10748E-04 | -3.78986E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.33 | mm | 0.02 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The first reading had no values for the diffractive surface. With them the printed focal length
  follows.
- The diffractive surface has power. A calculation that leaves it out gives another value for `f`.
