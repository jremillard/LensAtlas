# Miniature camera lens, 4 elements, 5.14 mm

- lens: US7206143B2/example-2
- source: US7206143B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 5.14 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 2.7108 | 1.0603 | 1.58313 / 59.38 | element 1 |
| 3 | -8.342 | 0.2982 | air |  |
| 4 | -3.2482 | 0.6 | 1.57268 / 33.51 | element 2, asphere |
| 5 | 4.6789 | 0.2875 | air | asphere |
| 6 | -38.8125 | 1.0811 | 1.50913 / 56.2 | element 3, asphere |
| 7 | -2.8236 | 0.11 | air | asphere |
| 8 | 1.8103 | 0.8 | 1.50913 / 56.2 | element 4, asphere |
| 9 | 1.5676 | 1.6 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.5119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 4.2272 | -8.4154E-04 | 3.3644E-02 | -1.6878E-02 | 7.1535E-03 |
| 5 | -1.5523 | 2.2157E-02 | -1.1749E-02 | 3.7361E-03 | -9.484E-04 |
| 6 | -19420 | 8.3063E-02 | -3.2821E-02 | 7.9071E-03 | -9.484E-04 |
| 7 | -11.829 | -2.858E-02 | 2.6824E-02 | -4.6918E-03 | 1.1729E-04 |
| 8 | -2.8662 | -3.4945E-02 | 6.4171E-03 | -3.8843E-04 | 0 |
| 9 | -3.1664 | -3.0308E-02 | 3.7325E-03 | -1.6144E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
