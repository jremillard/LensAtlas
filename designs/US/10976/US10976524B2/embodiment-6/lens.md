# Wide-angle lens, 5 elements, 2.09 mm, f/2.2

- lens: US10976524B2/embodiment-6
- source: US10976524B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.05
- f_number: 2.2
- half_field_deg: 62.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens system
with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is 2.05 mm
at f/2.2, with a half field of 62.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -3.288 | 0.296 | 1.54 / 55.9 | element 1, asphere |
| 3 | 41.328 | 0.692 | air | asphere |
| 4 | infinity | -0.01 | air | stop |
| 5 | 3.878 | 0.942 | 1.54 / 55.9 | element 2, asphere |
| 6 | -1.19 | 0.03 | air | asphere |
| 7 | 3.077 | 0.26 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.519 | 0.399 | air | asphere |
| 9 | -3.494 | 0.85 | 1.54 / 55.9 | element 4, asphere |
| 10 | -0.98 | 0.068 | air | asphere |
| 11 | 1.8 | 0.498 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.787 | 0.502 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -49.228 | 3.6977E-01 | -4.0806E-01 | 5.3605E-01 | -5.3612E-01 | 3.5957E-01 | -1.3466E-01 | 1.9871E-02 |
| 3 | -39.194 | 6.4964E-01 | -2.09E-01 | -1.8776E+00 | 1.0298E+01 | -2.3093E+01 | 2.6299E+01 | -1.1908E+01 |
| 5 | 13.656 | 1.1348E-02 | -9.5845E-01 | 9.3167E+00 | -5.8373E+01 | 2.0685E+02 | -3.9707E+02 | 3.1816E+02 |
| 6 | -0.80403 | 1.7053E-01 | -1.0982E+00 | 3.6285E+00 | -8.6111E+00 | 1.2808E+01 | -1.119E+01 | 4.1718E+00 |
| 7 | -7.2602 | -5.3199E-02 | -6.1328E-01 | 2.2338E+00 | -4.9285E+00 | 6.4178E+00 | -4.6486E+00 | 1.3784E+00 |
| 8 | -1.6499 | -2.1046E-01 | 2.0871E-01 | -2.2014E-01 | 2.244E-01 | -1.9168E-01 | 9.6602E-02 | -2.0528E-02 |
| 9 | 4.0815 | 1.8223E-01 | -4.1094E-01 | 6.7951E-01 | -5.6707E-01 | 2.52E-01 | -5.4213E-02 | 3.3881E-03 |
| 10 | -1.3301 | 1.2122E-01 | -1.8582E-01 | 8.5215E-02 | 6.2639E-02 | -5.3E-02 | 1.0296E-02 | -1.0075E-04 |
| 11 | -18.272 | -8.4584E-02 | -2.5275E-01 | 3.4693E-01 | -2.1469E-01 | 7.0512E-02 | -1.1662E-02 | 7.6188E-04 |
| 12 | -4.094 | -1.7344E-01 | 8.4718E-02 | -2.5996E-02 | 4.4602E-03 | -3.2383E-04 | -1.6538E-05 | 3.112E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.05 | mm | 0.0417 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of all five elements come out 0.8 to 1.1 % longer than printed too. The indices
  are cut off to two decimals (1.544 becomes 1.54) and the program of the patent works at a shorter
  wavelength. Both together explain the difference.
- The calculated focal length is 2.083 mm, 1.6 % above the printed 2.05 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
