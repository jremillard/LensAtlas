# Miniature camera lens, 6 elements, 2.3 mm, f/2.5

- lens: US12754399B2/table-1
- source: US12754399B2
- example: TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3
- f_number: 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Imaging optical system and image
pickup apparatus having the same". It has 6 elements and 12 aspheric surfaces. The focal length is
2.3 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.58756 um, first order. At another wavelength λ the path is φ λ / 0.58756 (λ in
  um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.5 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.45.
- Image: surface 16, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.576 | 0.4 | 1.53500 / 56.0 | element 1, asphere |
| 2 | 2.430 | 0.55 | air | asphere |
| 3 | infinity | 0.05 | air |  |
| 4 | 7.354 | 0.58 | 1.53500 / 56.0 | element 2, asphere |
| 5 | -3.977 | 0.09 | air | asphere |
| 6 | 22.112 | 0.87 | 1.53500 / 56.0 | element 3, asphere |
| 7 | -2.219 | 0.12 | air | asphere |
| 8 | -1.450 | 0.4 | 1.67070 / 19.3 | element 4, asphere |
| 9 | -2.978 | 0.1 | air | asphere |
| 10 | 4.760 | 0.73 | 1.53500 / 56.0 | element 5, asphere |
| 11 | -2.707 | 0.22 | air | asphere |
| 12 | 1.317 | 0.5 | 1.67070 / 19.3 | element 6, asphere |
| 13 | 0.908 | 0.79 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 | filter or cover glass, diffractive |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 99.0007 | 2.48086E-01 | -2.42915E-01 | 2.91689E-01 | -2.2465E-01 | 9.59098E-02 | -1.21432E-02 | -2.95944E-03 |
| 2 | 4.89422 | 3.6556E-01 | -8.43191E-02 | -1.8668E+00 | 1.12029E+01 | -2.75888E+01 | 3.3717E+01 | -1.63504E+01 |
| 4 | 0 | -1.0861E-02 | 1.79646E-01 | -6.50335E-01 | 7.01469E-01 | 0 | 0 | 0 |
| 5 | 0 | -8.90619E-03 | -4.86125E-02 | 8.44771E-02 | -1.88038E-02 | -4.1898E-02 | 0 | 0 |
| 6 | 0 | -4.08132E-03 | -4.54474E-02 | 9.77174E-04 | 8.27491E-02 | -4.01016E-02 | 0 | 0 |
| 7 | 0 | -7.51533E-02 | -3.28907E-02 | -3.45258E-02 | 4.12748E-02 | 0 | 0 | 0 |
| 8 | 0 | 5.214E-02 | 7.6777E-02 | -7.40533E-02 | 5.5581E-02 | -1.60881E-02 | 0 | 0 |
| 9 | 0 | -6.05322E-02 | 1.04622E-01 | -3.05453E-02 | -1.53191E-04 | 6.91537E-04 | 0 | 0 |
| 10 | 0 | 4.01857E-02 | -1.81149E-02 | 1.72265E-03 | -1.66674E-04 | 0 | 0 | 0 |
| 11 | 0 | 2.01306E-01 | -5.98149E-02 | 8.38921E-03 | -4.89678E-04 | 0 | 0 | 0 |
| 12 | -0.80492 | -1.61372E-01 | 3.19208E-02 | -4.59935E-03 | 2.10178E-04 | 0 | 0 | 0 |
| 13 | -2.72052 | -7.06132E-02 | 1.96761E-02 | -3.53477E-03 | 3.92793E-04 | -2.73824E-05 | 8.58965E-07 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 14 | -5.63346E-02 | -1.68445E-03 | 7.13021E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.258 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
