# Wide-angle lens, 7 elements, 1.219 mm, f/2

- lens: US11467374B2/example-3
- source: US11467374B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.219
- f_number: 2
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Fixed
focal length lens system and camera". It has 7 elements and 8 aspheric surfaces. The focal length is
1.219 mm at f/2, with a half field of 53.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.21 | 0.9992 | 1.8042 / 46.5 | element 1 |
| 2 | 4.4726 | 2.1876 | air |  |
| 3 | 3.9156 | 0.8047 | 1.53345 / 55.6 | element 2, asphere |
| 4 | 1.2058 | 2.4773 | air | asphere |
| 5 | -2.8723 | 1.3 | 1.65521 / 21.1 | element 3, asphere |
| 6 | -2.374 | 0.7329 | air | asphere |
| 7 | infinity | 0.0439 | air | stop |
| 8 | 6.3167 | 2.2205 | 1.618 / 63.4 | element 4 |
| 9 | -3.1688 | 0.2365 | air |  |
| 10 | -24.6112 | 0.7066 | 1.65521 / 21.1 | element 5, asphere |
| 11 | 2.0302 | 0.005 | 1.56732 / 42.8 | element 6, asphere |
| 12 | 2.0302 | 2.7741 | 1.53345 / 55.6 | element 7, asphere |
| 13 | -3.0921 | 1.332 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -2.51674 | -8.83375E-03 | 6.49374E-04 | -1.54212E-05 | 1.89715E-07 | 0 | 0 |
| 4 | -1.67908 | -1.40796E-03 | 4.12485E-02 | -3.29642E-02 | 1.31871E-02 | -2.73514E-03 | 2.36932E-04 |
| 5 | -0.121335 | -2.58259E-02 | -1.99024E-03 | 2.60442E-03 | -2.39229E-04 | -1.34352E-05 | 3.55303E-23 |
| 6 | -1.69983 | -1.67544E-02 | 9.97799E-04 | 6.84074E-04 | -1.28885E-04 | 2.89854E-06 | 3.55456E-23 |
| 10 | 137.896 | 1.20646E-02 | -1.82018E-02 | 5.98065E-03 | -6.85563E-04 | -1.53803E-05 | 3.55492E-23 |
| 11 | -0.540729 | 1.24227E-01 | -8.09833E-02 | 2.281E-02 | -2.63911E-03 | 5.60579E-05 | 3.55553E-23 |
| 12 | -0.540729 | 1.24227E-01 | -8.09833E-02 | 2.281E-02 | -2.63911E-03 | 5.60579E-05 | 3.55553E-23 |
| 13 | -15.7934 | -2.98131E-02 | 7.35249E-03 | -1.01434E-03 | 6.29967E-05 | 1.10828E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2186 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A14 of surface 3: the file had the value of surface 4. The patent prints 0.
