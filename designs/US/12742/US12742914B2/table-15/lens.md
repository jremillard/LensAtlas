# Miniature camera lens, 5 elements, 3.607 mm, f/8.26

- lens: US12742914B2/table-15
- source: US12742914B2
- example: Table 15, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.607
- f_number: 8.26
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.607 mm at f/8.26.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7297 | 0.8 | 1.543 / 56 | element 1, asphere |
| 2 | -135.7814 | 0.0238 | air | asphere |
| 3 | 10.1288 | 0.23 | 1.657 / 20.4 | element 2, asphere |
| 4 | 3.6614 | 0.2275 | air | asphere |
| 5 | infinity | 0.1 | 1.516 / 64.2 |  |
| 6 | infinity | 0.28 | 1.548 / 30 |  |
| 7 | infinity | 0.02 | 1.529 / 65.4 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | 57.7271 | 0.3657 | 1.534 / 55.7 | element 3, asphere |
| 10 | -9.2491 | 0.14 | air | asphere |
| 11 | 14.3492 | 0.45 | 1.647 / 21.5 | element 4, asphere |
| 12 | 4.2353 | 0.2578 | air | asphere |
| 13 | 0.9869 | 0.5201 | 1.534 / 55.7 | element 5, asphere |
| 14 | 0.81 | 0.5288 | air | asphere |
| 15 | infinity | 0.21 | air | stop |
| 16 | infinity | 0.2062 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.43782 | -0.019657 | -2.3463 | 94.107 | -1762.1 | 1.9934E+04 | -1.4964E+05 |
| 2 | 99 | -0.23076 | -2.5501 | 62.305 | -813.17 | 7230.4 | -4.623E+04 |
| 3 | -99 | -0.17874 | 0.57308 | -24.623 | 588.23 | -7317.1 | 5.6487E+04 |
| 4 | 9.1955 | -0.11543 | 3.8999 | -61.802 | 631.62 | -4384.4 | 2.1488E+04 |
| 9 | 99 | 0.030322 | -0.30846 | 2.1044 | -13.28 | 56.951 | -158.1 |
| 10 | -96.433 | 0.19732 | 0.67725 | -7.1254 | 24.931 | -53.766 | 82.624 |
| 11 | 60.358 | 0.29341 | 0.48772 | -4.2429 | 11.617 | -20.113 | 24.853 |
| 12 | -8.0517 | -0.31146 | 1.8438 | -4.5184 | 6.5693 | -6.4281 | 4.4649 |
| 13 | -2.5763 | -0.74702 | 1.3979 | -1.8939 | 1.77 | -1.1669 | 0.54126 |
| 14 | -0.96132 | -0.83995 | 1.1334 | -1.2618 | 1.0308 | -0.61158 | 0.2652 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.607 | mm | 0.0144 | printed | lens table of Table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
