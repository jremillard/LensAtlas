# Miniature camera lens, 5 elements, 3.282 mm, f/2.4

- lens: US8908289B2/example-11
- source: US8908289B2
- example: Example 11, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.282
- f_number: 2.4
- half_field_deg: 34.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.282 mm at
f/2.4, with a half field of 34.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.358 | 0.5 | 1.5319 / 55 | element 1, asphere |
| 2 | -7.7635 | 0.2 | air | asphere |
| 3 | 2.2274 | 1.01 | 1.4714 / 76.6 | element 2, asphere |
| 4 | -4.2269 | 0.25 | air | asphere |
| 5 | infinity | 0.308 | air | stop |
| 6 | -1.9509 | 0.529 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -5.0196 | 0.343 | air | asphere |
| 8 | 1.5483 | 0.573 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 2.9742 | 0.5 | air | asphere |
| 10 | 1.2432 | 0.495 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 1.052 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.79489 | 0 | 3.101099E-02 | 0 | -6.302003E-03 | 0 | 1.141159E-03 | 0 |
| 2 | -0.99999804 | 0 | 6.347971E-03 | 0 | 1.095542E-02 | 0 | -5.929318E-03 | 0 |
| 3 | -0.99999685 | -5.840834E-03 | -3.787749E-02 | -3.15242E-02 | 1.682276E-02 | 1.336209E-02 | -2.695738E-02 | -3.507075E-03 |
| 4 | -1.000009 | -3.996626E-03 | -5.814418E-02 | -2.427937E-02 | 1.223894E-02 | 1.50221E-02 | 4.974285E-03 | -2.574151E-03 |
| 6 | -0.7262346 | 0 | -7.906938E-02 | 0 | 8.210536E-02 | 0 | 6.698407E-02 | 0 |
| 7 | -0.399991 | 0 | -1.834744E-01 | 0 | 1.777867E-01 | 0 | -8.323675E-02 | 0 |
| 8 | -0.5738361 | 0 | -1.190222E-01 | 0 | 6.025195E-02 | 0 | -2.624234E-02 | 0 |
| 9 | -0.8699934 | 0 | -7.943755E-03 | 0 | -2.7171E-03 | 0 | 3.424171E-03 | 0 |
| 10 | -3.10034 | 0 | -1.109938E-01 | 0 | 1.058874E-02 | 0 | 2.839153E-03 | 0 |
| 11 | -2.687329 | 0 | -9.544687E-02 | 0 | 2.261449E-02 | 0 | -3.902381E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.913239E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 5.131714E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.183774E-02 | -1.046062E-03 | -8.788216E-03 | 1.604902E-04 | 2.493547E-03 | 1.562089E-03 | -1.310308E-03 |
| 4 | -8.133301E-03 | -5.173308E-03 | -2.902555E-03 | -1.516162E-05 | 2.303461E-03 | 2.856839E-03 | 0 |
| 6 | 9.698405E-02 | 0 | -1.605391E-01 | 0 | -4.029237E-01 | 0 | 5.211697E-01 |
| 7 | 6.671458E-02 | 0 | -4.387563E-02 | 0 | -1.463579E-03 | 0 | 1.118453E-02 |
| 8 | 5.38309E-03 | 0 | -6.710637E-05 | 0 | -1.978684E-04 | 0 | -6.292903E-06 |
| 9 | -1.14964E-03 | 0 | -4.473483E-04 | 0 | 2.197564E-04 | 0 | -3.549348E-05 |
| 10 | -8.905495E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 2.429436E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.282 | mm | 0.0131 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
