# Miniature camera lens, 6 elements, 4.829 mm, f/1.84

- lens: US11474328B2/embodiment-3
- source: US11474328B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.84
- half_field_deg: 41.11
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.76 mm at f/1.84, with a
half field of 41.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.549 | air | stop |
| 2 | 1.753 | 0.878 | 1.54 / 56 | element 1, asphere |
| 3 | 8.815 | 0.05 | air | asphere |
| 4 | 11.92 | 0.241 | 1.67 / 19.24 | element 2, asphere |
| 5 | 3.948 | 0.363 | air | asphere |
| 6 | 626.713 | 0.231 | 1.67 / 19.24 | element 3, asphere |
| 7 | 27478.857 | 0.374 | air | asphere |
| 8 | 5.953 | 0.366 | 1.54 / 56 | element 4, asphere |
| 9 | 3.384 | 0.288 | air | asphere |
| 10 | 7.88 | 0.57 | 1.54 / 56 | element 5, asphere |
| 11 | -2.189 | 0.743 | air | asphere |
| 12 | -1.864 | 0.45 | 1.54 / 56 | element 6, asphere |
| 13 | 8.226 | 0.308 | air | asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 |  |
| 15 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.75327 | 1.9904E-02 | -7.5475E-03 | 3.6064E-02 | -5.2565E-02 | 3.9894E-02 | -1.4608E-02 | 1.754E-03 |
| 3 | 47.594 | -1.3458E-01 | 2.7358E-01 | -4.2957E-01 | 4.7328E-01 | -3.5073E-01 | 1.4967E-01 | -2.7908E-02 |
| 4 | 97.59 | -1.49E-01 | 3.9168E-01 | -6.7451E-01 | 8.4203E-01 | -6.9309E-01 | 3.2701E-01 | -6.5734E-02 |
| 5 | -20.645 | -1.4717E-02 | 2.6902E-01 | -6.6676E-01 | 1.0976E+00 | -1.1048E+00 | 6.1033E-01 | -1.4007E-01 |
| 6 | 58.15 | -1.3088E-01 | 1.3689E-01 | -3.8154E-01 | 5.8856E-01 | -6.1094E-01 | 3.5525E-01 | -8.2166E-02 |
| 7 | 86.079 | -1.4259E-01 | 1.8572E-01 | -3.7008E-01 | 4.4629E-01 | -3.2899E-01 | 1.3332E-01 | -1.7988E-02 |
| 8 | -31.03 | -1.942E-01 | 1.7214E-01 | -1.1898E-01 | 4.1988E-02 | -1.8999E-03 | -2.021E-03 | 2.9834E-04 |
| 9 | -9.1547 | -1.8731E-01 | 1.0009E-01 | -4.3308E-02 | 1.3731E-03 | 7.1015E-03 | -2.2536E-03 | 2.0118E-04 |
| 10 | -0.021427 | -1.3461E-02 | -2.3009E-02 | 2.0346E-02 | -1.4537E-02 | 3.9992E-03 | -4.0554E-04 | 1.2019E-05 |
| 11 | -4.6541 | 3.2478E-02 | -1.369E-02 | 1.9712E-02 | -1.7002E-02 | 6.0042E-03 | -9.5198E-04 | 5.6802E-05 |
| 12 | -0.6652 | 5.5123E-02 | -3.6427E-02 | 1.6275E-02 | -3.5107E-03 | 4.0979E-04 | -2.513E-05 | 6.4335E-07 |
| 13 | -92.216 | -1.0837E-02 | -3.9768E-03 | 1.7257E-03 | -3.6822E-04 | 4.2613E-05 | -2.4396E-06 | 5.3908E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.11 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 4.848 mm, 1.8 % above the printed 4.76 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
