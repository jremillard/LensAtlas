# Miniature camera lens, 6 elements, 3.52 mm, f/2.1

- lens: US8717685B2/embodiment-9
- source: US8717685B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.52
- f_number: 2.1
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.52 mm at f/2.1, with a half field of
38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.657 | 0.434 | 1.592 / 60.6 | element 1, asphere |
| 2 | -19.57 | 0.015 | air | asphere |
| 3 | infinity | 0.081 | air | stop |
| 4 | 2.155 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.438 | 0.351 | air | asphere |
| 6 | 11.949 | 0.668 | 1.566 / 61.1 | element 3, asphere |
| 7 | -3.817 | 0.195 | air | asphere |
| 8 | -1.024 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.655 | 0.05 | air | asphere |
| 10 | 1.346 | 0.28 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.361 | 0.693 | air | asphere |
| 12 | 2.375 | 0.394 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.289 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5288 | -3.7526E-03 | 2.1471E-02 | -6.653E-02 | 7.6731E-02 | -4.0661E-02 | 0 | 0 |
| 2 | -1 | -8.8895E-02 | 2.9912E-01 | -5.0034E-01 | 4.0878E-01 | -1.4705E-01 | 0 | 0 |
| 4 | -22.954 | -2.8275E-02 | 9.125E-02 | -8.5593E-02 | -2.9297E-02 | 2.6074E-02 | 0 | 0 |
| 5 | -7.5509 | 1.4519E-03 | 1.5629E-02 | -1.8326E-04 | -5.7192E-02 | 1.8944E-02 | 1.888E-02 | 0 |
| 6 | -25.08 | -7.0653E-02 | 1.3802E-02 | -2.2664E-02 | -7.3361E-02 | 6.1224E-02 | 7.0387E-03 | 0 |
| 7 | -1.6431 | -1.0256E-01 | -5.1573E-02 | 1.6578E-02 | 7.4904E-02 | -7.2255E-02 | 1.5974E-02 | 0 |
| 8 | -4.9197 | -1.0133E-01 | -2.4251E-01 | 7.5486E-01 | -6.5803E-01 | 2.6606E-01 | -4.58E-02 | 0 |
| 9 | -0.55515 | -5.3676E-02 | -2.0419E-02 | 2.6444E-01 | -2.2948E-01 | 8.9426E-02 | -1.3568E-02 | 0 |
| 10 | -7.767 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 0.46589 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -17.757 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.1047 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.52 | mm | 0.0141 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
