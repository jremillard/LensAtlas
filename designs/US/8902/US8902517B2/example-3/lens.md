# Miniature camera lens, 5 elements, 3.138 mm, f/2.6

- lens: US8902517B2/example-3
- source: US8902517B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.138
- f_number: 2.6
- half_field_deg: 35.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.138 mm at
f/2.6, with a half field of 35.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.4269 | 0.38 | 1.5304 / 95 | element 1, asphere |
| 2 | -3.2624 | 0.2 | air | asphere |
| 3 | 1.625 | 0.935 | 1.4714 / 76.6 | element 2, asphere |
| 4 | -23.0624 | 0.25 | air | asphere |
| 5 | infinity | 0.352 | air | stop |
| 6 | -1.5473 | 0.393 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -4.5853 | 0.131 | air | asphere |
| 8 | 1.4438 | 0.469 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 4.0213 | 0.488 | air | asphere |
| 10 | 1.1842 | 0.495 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 1.0473 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.000009 | 0 | 4.859194E-02 | 0 | -9.132836E-03 | 0 | 4.261141E-04 | 0 |
| 2 | -0.99999495 | 0 | 4.09916E-02 | 0 | 7.78577E-03 | 0 | -7.671749E-03 | 0 |
| 3 | -0.109618 | -1.040387E-02 | 1.565921E-02 | -7.263646E-02 | 4.001743E-02 | 3.31321E-02 | -1.129072E-02 | -1.185513E-02 |
| 4 | -1.000009 | 1.93875E-03 | -7.728788E-02 | 8.722581E-02 | 3.647823E-02 | -1.269128E-01 | -8.969037E-02 | -9.844025E-03 |
| 6 | -0.7980792 | 0 | -1.483083E-01 | 0 | -5.05237E-02 | 0 | 3.828937E-01 | 0 |
| 7 | -0.603874 | 0 | -4.373704E-01 | 0 | 3.643191E-01 | 0 | -2.390382E-01 | 0 |
| 8 | -0.6111594 | 0 | -2.772613E-01 | 0 | 2.350772E-01 | 0 | -1.769319E-01 | 0 |
| 9 | -0.96036662 | 0 | 4.017503E-02 | 0 | -4.492649E-02 | 0 | 2.995498E-03 | 0 |
| 10 | -3.646033 | 0 | -1.407233E-01 | 0 | 9.96575E-03 | 0 | 1.039514E-02 | 0 |
| 11 | -2.793116 | 0 | -1.389301E-01 | 0 | 4.147431E-02 | 0 | -9.514833E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.176324E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 9.044472E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | -2.649476E-03 | -1.164522E-02 | -1.050538E-02 | 6.437395E-03 | 1.13243E-02 | 5.042392E-03 | -1.164085E-02 |
| 4 | 1.044432E-01 | 2.133982E-01 | 3.198343E-01 | -7.481527E-01 | -3.607263E-01 | 6.07218E-01 | 0 |
| 6 | -3.357953E-01 | 0 | -8.73295E+00 | 0 | 2.846775E+01 | 0 | -2.565173E+01 |
| 7 | 4.157279E-02 | 0 | 6.038151E-02 | 0 | -3.094079E-01 | 0 | 2.538462E-01 |
| 8 | 1.16555E-02 | 0 | 5.155364E-02 | 0 | -1.42513E-02 | 0 | -8.862931E-03 |
| 9 | 6.22916E-03 | 0 | -1.763531E-03 | 0 | -1.178358E-03 | 0 | 4.41033E-04 |
| 10 | -1.749834E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 1.008236E-03 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.138 | mm | 0.0126 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
