# Telephoto lens, 6 elements, 30.2572 mm, f/4.64

- lens: US12228699B2/table-15
- source: US12228699B2
- example: Table 15, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.2572
- f_number: 4.64
- half_field_deg: 5.935
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements and 8 aspheric surfaces. The focal length is 30.2572 mm at f/4.64, with a half field
of 5.935 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number 4.64 (focal length divided by entrance pupil diameter).
- Half field: 5.935 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.5 | 1.723 / 29.5 | element 1 |
| 2 | infinity | 5.5 | 1.723 / 29.5 | element 2 |
| 3 | infinity | 3 | air |  |
| 4 | 5.99 | 2.018 | 1.546 / 56.0 | element 3, asphere |
| 5 | -35.82 | 0.1 | air | asphere |
| 6 | -73.80 | 1.205 | 1.646 / 23.5 | element 4, asphere |
| 7 | 4.92 | 1.725 | air | asphere |
| 8 | 5.44 | 1.797 | 1.668 / 20.4 | element 5, asphere |
| 9 | -24.16 | 0.12 | air | asphere |
| 10 | 86.70 | 0.509 | 1.641 / 23.9 | element 6, asphere |
| 11 | 5.10 | 1.56 | air | asphere |
| 12 | infinity | 0.11 | 1.519 / 64.2 | filter or cover glass |
| 13 | infinity | 18.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -0.45851 | 1.6197E-04 | -1.3302E-05 | 9.3018E-06 | -2.5759E-06 | 4.4664E-07 | -4.8902E-08 | 3.2784E-09 | -1.2214E-10 | 1.9039E-12 |
| 5 | -7.2969 | 1.0675E-04 | 1.7175E-08 | 2.8333E-07 | 2.7246E-08 | 1.3522E-09 | 3.4755E-11 | -7.2615E-12 | -8.811E-13 | 2.4131E-13 |
| 6 | 95.275 | -1.9204E-04 | 1.1886E-05 | 1.8576E-07 | 1.1572E-08 | 1.4384E-09 | 1.7096E-10 | 1.8615E-11 | 1.0129E-12 | -8.8327E-14 |
| 7 | 0.15026 | -5.4117E-04 | -3.3702E-06 | -5.5843E-07 | 3.7729E-08 | 4.9881E-09 | 2.9567E-10 | -3.6637E-11 | -1.1475E-11 | -1.192E-12 |
| 8 | 0.37259 | -4.0155E-04 | 1.3906E-05 | -3.5388E-07 | -9.3184E-08 | -7.1301E-09 | -3.7241E-10 | 8.4723E-11 | 2.0133E-11 | 2.9317E-12 |
| 9 | -62.261 | 8.0371E-06 | 6.7874E-05 | -1.6802E-06 | -4.5978E-07 | 1.5795E-08 | 1.1918E-08 | -1.5972E-09 | 1.3615E-10 | -1.4094E-11 |
| 10 | -0.14428 | 3.1219E-07 | 2.7201E-07 | -1.2504E-07 | -3.3656E-08 | -6.1921E-09 | -1.13E-09 | -1.6761E-10 | -3.7593E-11 | -9.1302E-12 |
| 11 | 0.42961 | -5.9891E-04 | 1.4246E-05 | -3.1392E-06 | -5.645E-07 | -1.5658E-07 | -3.6195E-08 | 3.9954E-09 | 1.3527E-09 | 3.3116E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.2572 | mm | 0.177 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 5.935 deg | 3.2 | mm | 0.064 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
