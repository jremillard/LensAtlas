# Miniature camera lens, 6 elements, 3.62 mm, f/2.4

- lens: US8891183B2/embodiment-3
- source: US8891183B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.4
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
6 elements and 12 aspheric surfaces. The focal length is 3.62 mm at f/2.4, with a half field of 38.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.586 | 0.365 | 1.544 / 55.9 | element 1, asphere |
| 2 | -45.977 | -0.04 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 4.148 | 0.303 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.324 | 0.207 | air | asphere |
| 6 | 7.851 | 0.348 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.943 | 0.314 | air | asphere |
| 8 | -0.787 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.317 | 0.03 | air | asphere |
| 10 | 1.41 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 4.167 | 0.218 | air | asphere |
| 12 | 1.625 | 1.05 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.904 | 0.492 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.643 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0323 | -5.1096E-02 | -4.4586E-02 | -7.0362E-02 | 4.4585E-02 | -6.218E-03 | 0 | 0 |
| 2 | -20 | -3.3042E-01 | 7.5048E-01 | -1.3477E+00 | 1.3466E+00 | -5.8225E-01 | 0 | 0 |
| 4 | -20 | -3.774E-01 | 8.5362E-01 | -1.2941E+00 | 1.1706E+00 | -6.2362E-01 | 0 | 0 |
| 5 | -18.27 | -2.4737E-01 | -5.4675E-02 | 5.6936E-02 | -3.4657E-01 | 4.0398E-01 | -1.5853E-01 | 0 |
| 6 | -10.894 | -1.6056E-01 | -2.3055E-01 | -1.1685E-01 | 3.0256E-01 | -2.3452E-01 | 2.5399E-01 | 0 |
| 7 | -18.646 | -1.0636E-01 | -2.167E-01 | 2.6695E-02 | 1.3246E-01 | -1.6319E-01 | 1.7455E-01 | 0 |
| 8 | -3.2926 | -4.1454E-01 | 4.521E-02 | 5.5256E-01 | -6.1839E-01 | 5.0984E-01 | -1.8028E-01 | 0 |
| 9 | 1.2859 | -4.0061E-01 | 3.5489E-01 | -2.0691E-02 | -6.3656E-02 | 9.2322E-02 | -3.4216E-02 | 0 |
| 10 | -9.8794 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -11.073 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -2.9426 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
