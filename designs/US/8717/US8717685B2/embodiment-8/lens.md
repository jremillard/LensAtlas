# Miniature camera lens, 6 elements, 3.53 mm, f/2.1

- lens: US8717685B2/embodiment-8
- source: US8717685B2
- example: Embodiment 8, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.1
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.53 mm at f/2.1, with a half field of
38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.323 | 0.465 | 1.544 / 55.9 | element 1, asphere |
| 2 | -23.866 | 0.021 | air | asphere |
| 3 | infinity | 0.077 | air | stop |
| 4 | 2.222 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.418 | 0.339 | air | asphere |
| 6 | 10.222 | 0.654 | 1.566 / 61.1 | element 3, asphere |
| 7 | -3.797 | 0.205 | air | asphere |
| 8 | -0.996 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.584 | 0.05 | air | asphere |
| 10 | 1.341 | 0.28 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.424 | 0.7 | air | asphere |
| 12 | 2.392 | 0.37 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.27 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.66918 | 1.7526E-03 | 2.2059E-02 | -6.1935E-02 | 8.3146E-02 | -4.7234E-02 | 0 | 0 |
| 2 | -1 | -8.0148E-02 | 3.0288E-01 | -5.0425E-01 | 4.1289E-01 | -1.5306E-01 | 0 | 0 |
| 4 | -24.56 | -3.959E-02 | 9.3316E-02 | -8.8016E-02 | -4.8394E-02 | 3.8308E-02 | 0 | 0 |
| 5 | -7.5025 | 4.7711E-03 | 1.9018E-02 | -2.5408E-03 | -5.9012E-02 | 1.3804E-02 | 2.5331E-02 | 0 |
| 6 | -22.155 | -6.7126E-02 | 1.6918E-02 | -1.9985E-02 | -7.0183E-02 | 6.2874E-02 | 4.3731E-03 | 0 |
| 7 | -3.4383 | -9.778E-02 | -4.9969E-02 | 1.5671E-02 | 7.4047E-02 | -7.163E-02 | 1.7105E-02 | 0 |
| 8 | -4.854 | -1.0439E-01 | -2.3887E-01 | 7.5574E-01 | -6.5798E-01 | 2.662E-01 | -4.5607E-02 | 0 |
| 9 | -0.57018 | -5.3481E-02 | -2.1658E-02 | 2.6535E-01 | -2.2883E-01 | 8.962E-02 | -1.3733E-02 | 0 |
| 10 | -8.1733 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 0.607 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -18.886 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.1239 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
