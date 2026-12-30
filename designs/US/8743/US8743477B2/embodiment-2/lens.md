# Miniature camera lens, 6 elements, 3.08 mm, f/2.2

- lens: US8743477B2/embodiment-2
- source: US8743477B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.08 mm at f/2.2, with a
half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.073 | air | stop |
| 2 | 2.53 | 0.329 | 1.535 / 56.3 | element 1, asphere |
| 3 | 1.985 | 0.049 | air | asphere |
| 4 | 1.269 | 0.332 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.805 | 0.172 | air | asphere |
| 6 | 3.263 | 0.688 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.818 | 0.183 | air | asphere |
| 8 | -0.87 | 0.292 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.883 | 0.04 | air | asphere |
| 10 | -19.516 | 0.622 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.039 | 0.053 | air | asphere |
| 12 | 2.322 | 0.639 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.9 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.4213 | -1.4414E-02 | 1.2009E-01 | 1.9069E-02 | -1.6586E+00 | 3.7166E+00 | -2.7522E+00 |
| 3 | 1.0683 | -5.2197E-01 | 9.3795E-01 | -1.542E+00 | 2.0007E-01 | 6.6949E-01 | -3.4243E-01 |
| 4 | -5.0103 | -2.7619E-01 | 7.9882E-01 | -1.3619E+00 | -9.5462E-01 | 3.689E+00 | -3.3569E+00 |
| 5 | -2.3233 | -1.5591E-01 | 2.9858E-01 | -6.2826E-01 | 4.0466E-01 | -2.2197E-01 | 4.4876E-02 |
| 6 | -2.1551 | -1.5091E-01 | -1.6846E-02 | -5.5774E-02 | -1.1381E-01 | 1.83E-01 | -4.3849E-02 |
| 7 | -0.20682 | -4.5708E-04 | -2.0845E-01 | 7.9487E-03 | -8.9672E-04 | 7.1524E-02 | -2.7474E-02 |
| 8 | -1.2356 | 4.4858E-01 | -7.992E-01 | 1.0931E+00 | -9.9829E-01 | 5.7899E-01 | -1.6044E-01 |
| 9 | -0.88869 | 1.5728E-01 | -2.2894E-01 | 3.3781E-01 | -2.6094E-01 | 1.0049E-01 | -1.5035E-02 |
| 10 | 3 | -1.3751E-01 | 1.8471E-01 | -1.1275E-01 | 1.5832E-02 | 7.8688E-03 | -1.8982E-03 |
| 11 | -3.4833 | -3.7022E-02 | 6.0129E-04 | 1.0919E-01 | -8.617E-02 | 2.5294E-02 | -2.7051E-03 |
| 12 | -6.9812 | -7.1191E-02 | 2.7165E-02 | -7.9419E-03 | 8.1333E-04 | 1.8724E-04 | -5.0425E-05 |
| 13 | -4.6026 | -5.3459E-02 | 1.9953E-02 | -6.0165E-03 | 1.0773E-03 | -1.0674E-04 | 4.1649E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
