# Miniature camera lens, 4 elements, 2.16 mm, f/1.949

- lens: US11586014B2/embodiment-3
- source: US11586014B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.16
- f_number: 1.949
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 4 elements and 8 aspheric surfaces. The focal length is 2.16 mm at f/1.949, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.009 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.366 | 0.512 | 1.5439 / 55.95 | element 1, asphere |
| 2 | -3.7 | 0.172 | air | asphere |
| 3 | 5.259 | 0.306 | 1.64 / 23.54 | element 2, asphere |
| 4 | 1.694 | 0.166 | air | asphere |
| 5 | -6.599 | 0.681 | 1.5439 / 55.95 | element 3, asphere |
| 6 | -0.681 | 0.06 | air | asphere |
| 7 | 1.026 | 0.3 | 1.5439 / 55.95 | element 4, asphere |
| 8 | 0.446 | 0.498 | air | asphere |
| 9 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 10 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.3235 | -1.1808E-01 | -2.4193E+00 | 2.8171E+01 | -2.0509E+02 | 8.127E+02 | -1.6728E+03 | 1.3898E+03 |
| 2 | -20.072 | -7.8722E-01 | 1.0437E+00 | -1.9622E+00 | 2.4976E-01 | 1.3073E+01 | -3.6687E+01 | 3.1718E+01 |
| 3 | -20.564 | -1.1642E+00 | 1.4959E+00 | -4.7477E+00 | 2.827E+01 | -7.5449E+01 | 9.4041E+01 | -4.5229E+01 |
| 4 | 0.13547 | -6.1466E-01 | 4.4555E-01 | -5.2467E-01 | 1.9246E+00 | -4.3344E+00 | 4.8001E+00 | -2.0761E+00 |
| 5 | -7.3953 | 4.3163E-01 | -9.083E-01 | 1.144E+00 | -1.9103E+00 | 2.8074E+00 | -1.5404E+00 | 6.4618E-02 |
| 6 | -0.90115 | 5.9155E-01 | 3.1361E-01 | -4.9515E+00 | 1.5225E+01 | -2.3365E+01 | 1.8395E+01 | -5.7556E+00 |
| 7 | -17.888 | -1.705E-01 | -1.6758E-01 | -9.5144E-02 | 8.2376E-01 | -1.2452E+00 | 8.2896E-01 | -2.0584E-01 |
| 8 | -3.8547 | -3.0207E-01 | 3.0165E-01 | -2.9273E-01 | 2.0774E-01 | -9.7578E-02 | 2.6351E-02 | -3.073E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.16 | mm | 0.0109 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The focal length 2.168 mm of the first reading belongs to another embodiment. The table of values
  prints 2.16 mm for embodiment 3; the lens table gives 2.170 mm.
- The F-number 1.949 is the one printed for embodiment 3 in the table that compares the embodiments.
