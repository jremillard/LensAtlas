# Miniature camera lens, 5 elements, 4.251 mm, f/2

- lens: US10670846B2/table-4
- source: US10670846B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.251
- f_number: 2
- half_field_deg: 58.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by YOUNG OPTICS INC. from the patent "Optical lens". It has 5 elements and 8
aspheric surfaces. The focal length is 4.251 mm at f/2, with a half field of 58.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um). A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 58.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.46 | 0.7 | 1.53 / 55.75 | element 1, asphere |
| 2 | 3.22 | 2.5 | air | asphere |
| 3 | -16.90 | 4.24 | 1.64 / 23.97 | element 2, asphere |
| 4 | -7.07 | 1.45 | air | asphere |
| 5 | infinity | 0.71 | air | stop |
| 6 | 8.51 | 1.82 | 1.53 / 55.75 | element 3, asphere |
| 7 | -10.73 | 0.1 | air | asphere, diffractive |
| 8 | -42.05 | 0.7 | 1.64 / 23.97 | element 4, asphere |
| 9 | 6.25 | 0.2 | air | asphere |
| 10 | 6.59 | 2.86 | 1.44 / 94.95 | element 5 |
| 11 | -5.56 | 6.38 | air |  |
| 12 | infinity | 0.61 | 1.52 / 64.17 | filter or cover glass |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 7.05E-05 | -2.97E-06 |
| 2 | 0 | 3.92E-04 | 4.84E-05 |
| 3 | 0 | 2.12E-04 | 1.37E-05 |
| 4 | 0 | 1.1E-03 | -9.42E-05 |
| 6 | 0 | 2.6E-03 | 5.41E-05 |
| 7 | 0 | 2.97E-03 | 2.95E-04 |
| 8 | 0 | 2.34E-04 | 1.16E-04 |
| 9 | 0 | 7.68E-04 | 7.23E-07 |

| surface | C2 | C4 |
|---|---|---|
| 7 | -5.74E-04 | 6.62E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.251 | mm | 0.0572 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Surface 7 is diffractive (Table 6 of the patent, C1 and C2 of its Equation 2, which are C2 and C4
  here). The patent does not print the design wavelength; the d line is taken. With this surface and
  the printed indices the rays meet within 3 micrometers; the focal length is then 4.270 mm.
- The patent prints 7.54 mm as the maximum image height. It is the diameter of the image: the chief
  ray at 58.85 degrees lands at 3.79 mm.
- The patent rounds the indices to two decimals, so the focal length that follows from the table can
  differ a little from the printed one.
