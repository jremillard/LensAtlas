# Camera lens, 7 elements, f/1.56

- lens: US10976523B2/table-1
- source: US10976523B2
- example: Table 1, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.56
- half_field_deg: 39.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens assembly".
It has 7 elements with 14 aspheric surfaces. The patent prints no focal length; the table gives
3.997 mm at f/1.56, with a half field of 39.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.10105 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8964 | 0.6777 | 1.55 / 56.1 | element 1, asphere |
| 2 | 5.0816 | 0.1 | air | asphere |
| 3 | 9.5706 | 0.2013 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.3512 | 0.2021 | air | asphere |
| 5 | 2.0219 | 0.4382 | 1.55 / 56.1 | element 3, asphere |
| 6 | 6.9822 | 0.5378 | air | asphere |
| 7 | -5.0548 | 0.2043 | 1.65 / 23.5 | element 4, asphere |
| 8 | -9.367 | 0.1006 | air | asphere |
| 9 | 5.3798 | 0.4553 | 1.55 / 56.1 | element 5, asphere |
| 10 | 3.925 | 0.2032 | air | asphere |
| 11 | 3.1807 | 0.6092 | 1.65 / 23.5 | element 6, asphere |
| 12 | -5.0886 | 0.2519 | air | asphere |
| 13 | -2.7564 | 0.2 | 1.54 / 55.7 | element 7, asphere |
| 14 | 2.6278 | 0.7719 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0651 | -1.022E-02 | 3.567E-03 | -2.014E-02 | 1.4214E-02 | -2.48E-03 | -5.71E-03 | 4.281E-03 |
| 2 | 2.6313 | 9.777E-03 | -7.881E-02 | 1.0056E-01 | -2.0637E-01 | 2.6886E-01 | -1.9263E-01 | 7.7579E-02 |
| 3 | -99 | -1.328E-02 | -4.666E-02 | 7.1207E-02 | -1.4921E-01 | 2.3897E-01 | -2.0857E-01 | 9.9758E-02 |
| 4 | -24.5532 | -2.017E-02 | -4.052E-02 | 7.6198E-02 | -1.3542E-01 | 2.4937E-01 | -2.8931E-01 | 1.8897E-01 |
| 5 | -1.0517 | -5.868E-02 | 1.7225E-02 | -7.443E-02 | 1.0228E-01 | -8.489E-02 | 8.832E-03 | 4.9761E-02 |
| 6 | 16.9241 | -1.295E-02 | -6.86E-02 | 1.9685E-01 | -7.2608E-01 | 1.4488E+00 | -1.7213E+00 | 1.228E+00 |
| 7 | 12.7776 | 6.3019E-02 | -6.0066E-01 | 1.2894E+00 | -1.4439E+00 | 3.0043E-01 | 1.3348E+00 | -1.6597E+00 |
| 8 | 36.5439 | 2.3723E-01 | -1.1726E+00 | 2.4599E+00 | -3.3477E+00 | 2.9952E+00 | -1.6375E+00 | 5.0393E-01 |
| 9 | 5.9487 | 1.6497E-01 | -5.3239E-01 | 8.4821E-01 | -9.4246E-01 | 6.8516E-01 | -3.0589E-01 | 7.5012E-02 |
| 10 | -98.5346 | 1.968E-02 | -3.027E-02 | 4.0024E-02 | -6.42E-02 | 5.3165E-02 | -2.497E-02 | 7.003E-03 |
| 11 | -23.5967 | -4.648E-02 | 6.0779E-02 | -2.0016E-01 | 2.2503E-01 | -1.3679E-01 | 4.8906E-02 | -1.004E-02 |
| 12 | -12.5163 | 1.5596E-01 | -1.183E-01 | -3.025E-02 | 5.1385E-02 | -1.259E-02 | -3.06E-03 | 2.012E-03 |
| 13 | -0.0471 | 1.0493E-01 | -1.852E-02 | -2.0657E-01 | 2.4725E-01 | -1.3209E-01 | 3.9137E-02 | -6.65E-03 |
| 14 | -31.1087 | 5.1371E-02 | -1.4214E-01 | 1.0463E-01 | -4.105E-02 | 9.422E-03 | -1.28E-03 | 9.75E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.24E-03 | 1.37E-04 |
| 2 | -1.669E-02 | 1.5E-03 |
| 3 | -2.488E-02 | 2.558E-03 |
| 4 | -6.526E-02 | 9.541E-03 |
| 5 | -3.543E-02 | 7.801E-03 |
| 6 | -4.8156E-01 | 7.9666E-02 |
| 7 | 8.1033E-01 | -1.5006E-01 |
| 8 | -7.523E-02 | 3.517E-03 |
| 9 | -7.18E-03 | -2.3E-04 |
| 10 | -1.11E-03 | 7.67E-05 |
| 11 | 1.073E-03 | -4.5E-05 |
| 12 | -3.5E-04 | 2.14E-05 |
| 13 | 6.06E-04 | -2.3E-05 |
| 14 | -3.6E-06 | 3.65E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.7719 | mm | 0.08 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.997 mm follows from the table.
- The F-number was added in the second check from the text of the patent. The F-number is f/EPD in
  the table of conditions.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1 to 14 were missing or had been read wrongly.
