# Miniature camera lens, 3 elements, 2.34 mm, f/3

- lens: US8786964B2/embodiment-6
- source: US8786964B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.34
- f_number: 3
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.34 mm at f/3, with a half field of
30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.722 | 0.435 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.773 | 0.022 | air | asphere |
| 3 | infinity | 0.11 | air | stop |
| 4 | -1.883 | 0.508 | 1.64 / 23.3 | element 2, asphere |
| 5 | 21.213 | 0.144 | air | asphere |
| 6 | -100 | 0.98 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.546 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.079435 | -9.6151E-02 | 3.1435E+00 | -1.4301E+01 | 3.3932E+01 | -3.1789E-02 | 0 | 0 |
| 2 | -16.238 | 3.8576E-01 | 8.1528E-01 | -1.4234E+01 | 7.2528E+01 | -5.3673E-04 | 0 | 0 |
| 4 | -28.819 | -4.3727E-01 | 4.9101E-01 | -8.4982E+00 | -1.0043E+01 | -2.6952E+01 | 0 | 0 |
| 5 | -1 | 8.7719E-02 | 1.7864E+00 | -3.7696E+00 | -1.0325E+01 | 3.4745E+01 | 0 | 0 |
| 6 | -1 | -5.5425E-01 | 4.4479E-01 | -9.4161E-01 | -1.8466E+00 | 8.5416E-01 | -1.3142E+01 | -5.8522E+01 |
| 7 | -21.17 | -1.2229E-01 | -2.5577E-02 | -1.1904E-01 | 1.1731E-01 | -2.4475E-02 | -3.6674E-02 | 1.2697E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.34 | mm | 0.00936 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
