# Miniature camera lens, 7 elements, 5.433 mm, f/1.77

- lens: US12687694B2/embodiment-3
- source: US12687694B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.433
- f_number: 1.77
- half_field_deg: 42.69
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAG Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 7 elements and 14 aspheric surfaces. The focal length is 5.433 mm at f/1.77, with a half
field of 42.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.696 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.024 | 0.77 | 1.5831 / 59.38 | element 1, asphere |
| 2 | 4.884 | 0.192 | air | asphere |
| 3 | 30.756 | 0.277 | 1.67 / 19.39 | element 2, asphere |
| 4 | 9.22 | 0.337 | air | asphere |
| 5 | 14.272 | 0.289 | 1.67 / 19.39 | element 3, asphere |
| 6 | 13.906 | 0.26 | air | asphere |
| 7 | -959.459 | 0.363 | 1.4969 / 81.53 | element 4, asphere |
| 8 | -48.7 | 0.518 | air | asphere |
| 9 | 3.944 | 0.34 | 1.5658 / 37.85 | element 5, asphere |
| 10 | 3.335 | 0.339 | air | asphere |
| 11 | 2.553 | 0.35 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 19.178 | 0.968 | air | asphere |
| 13 | -2.327 | 0.35 | 1.5438 / 56.03 | element 7, asphere |
| 14 | 9.916 | 0.3 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.276 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1032 | 1.6627E-02 | 1.1738E-02 | -1.934E-02 | 2.4516E-02 | -1.6537E-02 | 5.8719E-03 | -8.6752E-04 |
| 2 | -69.979 | 6.243E-02 | -1.0387E-01 | 1.687E-01 | -2.2978E-01 | 2.2426E-01 | -1.4548E-01 | 5.8783E-02 |
| 3 | 10 | -1.9042E-02 | 1.9461E-02 | -5.0445E-03 | 1.0027E-02 | -1.156E-02 | 5.3471E-03 | -8.2429E-04 |
| 4 | 22 | -6.4762E-03 | 2.0684E-02 | 1.2442E-02 | 3.0609E-03 | -3.8029E-02 | 4.7265E-02 | -2.4316E-02 |
| 5 | -9.1207 | -5.292E-02 | 2.0835E-02 | -3.7477E-02 | 4.4901E-02 | -3.3651E-02 | 1.3738E-02 | -2.2155E-03 |
| 6 | -78.079 | -5.3534E-02 | 2.9055E-02 | -4.7634E-02 | 4.8402E-02 | -2.9644E-02 | 1.076E-02 | -1.6151E-03 |
| 7 | -10 | -6.5624E-02 | 5.5574E-02 | -1.5452E-01 | 2.457E-01 | -2.4031E-01 | 1.4386E-01 | -4.9885E-02 |
| 8 | -10 | -6.9103E-02 | 3.8829E-02 | -4.6152E-02 | 3.0762E-02 | -1.1296E-02 | 1.5529E-03 | 4.8043E-04 |
| 9 | -16.302 | -1.0128E-01 | 1.0938E-01 | -1.0894E-01 | 7.8832E-02 | -4.0335E-02 | 1.3492E-02 | -2.7858E-03 |
| 10 | -10 | -1.7459E-01 | 1.3431E-01 | -9.4411E-02 | 5.171E-02 | -2.0022E-02 | 4.9819E-03 | -7.4057E-04 |
| 11 | -1.0779 | -4.7135E-02 | -4.6662E-03 | -1.654E-03 | 1.6047E-03 | -3.7261E-04 | 4.3525E-05 | -2.8518E-06 |
| 12 | 21.813 | 6.1556E-02 | -4.6072E-02 | 1.4937E-02 | -2.9223E-03 | 3.6688E-04 | -2.9646E-05 | 1.4841E-06 |
| 13 | -3.897 | -4.9209E-02 | 3.0679E-02 | -8.4023E-03 | 1.3798E-03 | -1.4611E-04 | 1.0099E-05 | -4.4107E-07 |
| 14 | -9.2012 | -5.2596E-02 | 2.4675E-02 | -7.3165E-03 | 1.3187E-03 | -1.5092E-04 | 1.1052E-05 | -4.9954E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | -1.3338E-02 | 1.2942E-03 |
| 3 | 0 | 0 |
| 4 | 4.9569E-03 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 9.1598E-03 | -6.9001E-04 |
| 8 | -2.0456E-04 | 2.056E-05 |
| 9 | 3.2067E-04 | -1.5614E-05 |
| 10 | 5.9498E-05 | -1.9843E-06 |
| 11 | 1.0058E-07 | -1.4961E-09 |
| 12 | -4.1588E-08 | 4.9376E-10 |
| 13 | 1.1045E-08 | -1.2066E-10 |
| 14 | 1.2646E-08 | -1.3675E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.433 | mm | 0.0217 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Damaged numbers of the aspheric table in the text, read as they must be: surface 3, "1.946IE-02"
  as 0.019461; surface 12, "1.484IE-06" as 1.4841e-06.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
