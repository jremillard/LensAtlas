# Miniature camera lens, 6 elements, 4.642 mm, f/2.2

- lens: US10281685B1/embodiment-2
- source: US10281685B1
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.642
- f_number: 2.2
- half_field_deg: 40.155
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.642 mm at f/2.2, with a half field of
40.155 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.25 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.155 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.714 | 0.62 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 18.197 | 0.056 | air | asphere |
| 3 | 9.744 | 0.249 | 1.6448 / 22.44 | element 2, asphere |
| 4 | 3.267 | 0.541 | air | asphere |
| 5 | 40.089 | 0.207 | 1.713 / 53.87 | element 3, asphere |
| 6 | -20.781 | 0.326 | air | asphere |
| 7 | -5.113 | 0.419 | 1.6355 / 23.97 | element 4, asphere |
| 8 | -11.588 | 0.374 | air | asphere |
| 9 | 3.209 | 0.696 | 1.5352 / 56.12 | element 5, asphere |
| 10 | -10.468 | 0.66 | air | asphere |
| 11 | -1.303 | 0.251 | 1.5352 / 56.12 | element 6, asphere |
| 12 | -7.998 | 0.35 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.22842 | 5.6157E-03 | 6.8386E-03 | -2.3404E-02 | 1.6281E-03 | 2.8988E-03 | 1.7378E-02 | -1.8762E-02 |
| 2 | 181.11 | -1.0978E-01 | 1.1967E-01 | -3.746E-02 | -4.9463E-02 | 2.6714E-03 | 1.368E-02 | -3.6322E-03 |
| 3 | 51.336 | -1.4829E-01 | 2.03E-01 | -6.0596E-02 | -4.5754E-02 | -7.3572E-03 | 1.4555E-02 | 6.4286E-03 |
| 4 | 4.1261 | -6.7617E-02 | 1.023E-01 | -2.8461E-02 | 2.5259E-03 | -4.2275E-02 | 4.3158E-02 | -9.7686E-03 |
| 5 | 0 | -1.172E-01 | -2.875E-02 | -8.5063E-03 | -1.5259E-02 | 4.966E-02 | 3.2178E-04 | -7.6597E-03 |
| 6 | -9.1509 | -9.2086E-02 | -4.0702E-02 | 1.1055E-02 | 2.1487E-02 | -7.8153E-03 | 6.2468E-03 | 8.0717E-04 |
| 7 | -73.897 | -1.0605E-01 | 7.623E-02 | -1.3843E-02 | -1.8656E-03 | 1.4648E-03 | -1.4444E-03 | 3.298E-04 |
| 8 | -32.494 | -1.1347E-01 | 6.0745E-02 | -2.32E-03 | -2.3906E-03 | -3.3003E-04 | 1.2958E-04 | 5.4665E-06 |
| 9 | -4.3263 | -7.1925E-02 | 3.8189E-03 | 2.3257E-04 | -9.6759E-04 | 5.9599E-04 | -1.8792E-04 | 2.3164E-05 |
| 10 | 0 | 2.5189E-02 | -3.0081E-02 | 9.0092E-03 | -1.5506E-03 | 1.7534E-04 | -1.5242E-05 | 5.6006E-07 |
| 11 | -1.8859 | 2.1673E-02 | -1.5743E-02 | 5.8098E-03 | -9.9064E-04 | 8.9652E-05 | -4.2286E-06 | 8.3854E-08 |
| 12 | -11.264 | 6.4546E-03 | -8.15E-03 | 2.6466E-03 | -5.1351E-04 | 5.2527E-05 | -2.6667E-06 | 6.0155E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.642 | mm | 0.0186 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent.
