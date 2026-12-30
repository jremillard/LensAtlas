# Miniature camera lens, 4 elements, 4.256 mm, f/2.24

- lens: US10921557B2/table-14
- source: US10921557B2
- example: Table 14, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.256
- f_number: 2.24
- half_field_deg: 22.529
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system
of camera lens assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.256 mm
at f/2.24, with a half field of 22.529 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0629 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.529 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2778 | 0.7436 | 1.528 / 55.78 | element 1, asphere |
| 2 | 4.2149 | 0.5099 | air | asphere |
| 3 | 2.4455 | 0.25 | 1.528 / 55.78 | element 2, asphere |
| 4 | 2.0473 | 0.3953 | air | asphere |
| 5 | -7.2354 | 0.243 | 1.622 / 23.53 | element 3, asphere |
| 6 | 38.752 | 0.6982 | air | asphere |
| 7 | -32.1547 | 0.37 | 1.528 / 55.78 | element 4, asphere |
| 8 | 3.8425 | 0.053 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.17 |  |
| 10 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.3259 | 1.8752E-02 | -5.104E-02 | 1.2377E-01 | -1.3354E-01 | 5.6256E-02 | 1.1079E-02 | -1.186E-02 |
| 2 | 6.7683 | -1.4825E-03 | 4.4649E-04 | 1.1817E-02 | -3.3963E-02 | 3.7787E-02 | -2.8131E-02 | 6.775E-03 |
| 3 | 2.5172 | 6.5526E-02 | -2.9416E-01 | 1.7133E+00 | -2.6488E+00 | -2.1044E+00 | 1.107E+01 | -8.9033E+00 |
| 4 | 2.8462 | -2.8042E-02 | 4.9982E-01 | -2.0348E+00 | 5.1222E+00 | 2.1632E+00 | -2.7349E+01 | 3.2299E+01 |
| 5 | 25.0132 | -2.7561E-01 | -1.073E+00 | 7.1781E+00 | -3.089E+01 | 7.7208E+01 | -1.0338E+02 | 5.4734E+01 |
| 6 | 50 | -2.6455E-01 | 4.3708E-01 | -1.8219E+00 | 5.3347E+00 | -8.3698E+00 | 6.6714E+00 | -2.175E+00 |
| 7 | 50 | -4.0948E-01 | 7.379E-01 | -1.1939E+00 | 1.2722E+00 | -7.6319E-01 | 2.3757E-01 | -3.0083E-02 |
| 8 | -99.99 | -2.2991E-01 | 2.1209E-01 | -1.9481E-01 | 8.9887E-02 | -9.9298E-03 | -5.2622E-03 | 1.2885E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.256 | mm | 0.017 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.085 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number, the field and the focal length were added in the second check from the text of the
  patent.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1 to 8 were missing or had been read wrongly.
