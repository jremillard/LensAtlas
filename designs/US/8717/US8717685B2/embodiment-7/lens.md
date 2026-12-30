# Miniature camera lens, 6 elements, 3.58 mm, f/2.2

- lens: US8717685B2/embodiment-7
- source: US8717685B2
- example: Embodiment 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.2
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.58 mm at f/2.2, with a half field of
37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.151 | air | stop |
| 2 | 2.327 | 0.369 | 1.566 / 61.1 | element 1, asphere |
| 3 | -94.148 | 0.1 | air | asphere |
| 4 | 1.97 | 0.24 | 1.607 / 26.6 | element 2, asphere |
| 5 | 1.265 | 0.331 | air | asphere |
| 6 | 7.607 | 0.747 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.293 | 0.194 | air | asphere |
| 8 | -0.959 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.779 | 0.05 | air | asphere |
| 10 | 1.19 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.676 | 0.684 | air | asphere |
| 12 | 2.487 | 0.335 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.24 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.20334 | 1.5E-02 | 1.4281E-02 | 3.1077E-02 | -5.0221E-02 | 5.4398E-02 | 0 | 0 |
| 3 | -1 | -5.3975E-02 | 3.3101E-01 | -5.186E-01 | 3.9897E-01 | -7.5482E-02 | 0 | 0 |
| 4 | -22.046 | -1.5515E-02 | 1.8953E-02 | -4.5852E-02 | -4.5622E-02 | 3.1751E-02 | 0 | 0 |
| 5 | -6.9688 | 3.1792E-02 | -4.1135E-02 | 2.1767E-02 | -4.3091E-02 | 8.0083E-03 | 1.1446E-02 | 0 |
| 6 | -30 | -5.3692E-02 | 2.2256E-02 | -3.0672E-02 | -3.3724E-02 | 5.9099E-02 | -1.5546E-02 | 0 |
| 7 | -30 | -1.4866E-01 | -8.3818E-02 | 5.4273E-02 | 8.1333E-02 | -8.4371E-02 | 2.1378E-02 | 0 |
| 8 | -6.0624 | -7.0575E-02 | -2.9435E-01 | 7.5303E-01 | -6.4391E-01 | 2.6898E-01 | -4.8264E-02 | 0 |
| 9 | -0.81683 | -5.7849E-02 | 1.0028E-02 | 2.2709E-01 | -2.3198E-01 | 1.0079E-01 | -1.6498E-02 | 0 |
| 10 | -8.9349 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 1.3753 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -24.026 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -4.6029 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
