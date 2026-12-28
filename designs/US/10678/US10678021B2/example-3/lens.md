# Miniature camera lens, 6 elements, 5.56 mm, f/1.85

- lens: US10678021B2/example-3
- source: US10678021B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.56
- f_number: 1.85
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.56 mm at f/1.85, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7 | air | stop |
| 2 | 1.8455 | 0.8971 | 1.544 / 55.86 | element 1, asphere |
| 3 | 10.8183 | 0.0768 | air | asphere |
| 4 | 13.4155 | 0.272 | 1.661 / 20.37 | element 2, asphere |
| 5 | 4.1391 | 0.5373 | air | asphere |
| 6 | 37.3848 | 0.3132 | 1.661 / 20.37 | element 3, asphere |
| 7 | 27.8952 | 0.1923 | air | asphere |
| 8 | -6.2573 | 0.6606 | 1.535 / 55.66 | element 4, asphere |
| 9 | -3.6041 | 0.6714 | air | asphere |
| 10 | 10.2553 | 0.56 | 1.661 / 20.37 | element 5, asphere |
| 11 | 359.8995 | 0.236 | air | asphere |
| 12 | 38.8894 | 0.5029 | 1.535 / 55.66 | element 6, asphere |
| 13 | 2.321 | 0.7677 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.946121E-04 | 5.786111E-03 | -4.149531E-03 | 1.929501E-03 | -2.96148E-04 | 6.614429E-05 | -2.468631E-05 |
| 3 | 0 | 2.26708E-02 | -8.749157E-02 | 1.610588E-01 | -1.573373E-01 | 8.642653E-02 | -2.498795E-02 | 2.952803E-03 |
| 4 | 0 | 2.353818E-02 | -5.306485E-02 | 1.040789E-01 | -9.874235E-02 | 5.254263E-02 | -1.424717E-02 | 1.563187E-03 |
| 5 | 0 | 3.022076E-02 | -4.4061E-03 | 2.695961E-02 | -4.023377E-02 | 6.427705E-02 | -5.243613E-02 | 1.777252E-02 |
| 6 | 0 | -4.770152E-02 | -7.447459E-02 | 8.800908E-02 | -4.356354E-02 | -3.543918E-02 | 4.708012E-02 | -1.320184E-02 |
| 7 | 0 | -4.20254E-02 | -7.80299E-02 | 9.080999E-02 | -5.752268E-02 | 1.912507E-02 | -2.129969E-04 | -8.224367E-04 |
| 8 | 0 | -1.748117E-02 | -1.648781E-02 | -2.216618E-02 | 9.115253E-02 | -7.928899E-02 | 3.333797E-02 | -7.644853E-03 |
| 9 | -4.6 | -4.754487E-02 | 2.162668E-02 | -2.887865E-02 | 4.078847E-02 | -2.425107E-02 | 7.445778E-03 | -1.26098E-03 |
| 10 | 0 | -2.811301E-03 | -4.769532E-02 | 1.665962E-02 | 1.827636E-03 | -2.679381E-03 | 7.527842E-04 | -1.03232E-04 |
| 11 | 0 | 6.393265E-02 | -8.756304E-02 | 4.030752E-02 | -1.049712E-02 | 1.740165E-03 | -1.999273E-04 | 1.664855E-05 |
| 12 | 0 | -8.704856E-02 | 2.196503E-02 | -2.756181E-03 | 2.027897E-04 | -8.016603E-06 | 7.067856E-08 | 5.850558E-09 |
| 13 | -12.47092 | -6.468958E-02 | 2.013024E-02 | -2.998648E-03 | -6.512143E-05 | 9.292714E-05 | -1.468296E-05 | 1.118834E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 9.210592E-04 | -4.574249E-05 |
| 9 | 1.122233E-04 | -4.10691E-06 |
| 10 | 7.637359E-06 | -2.61743E-07 |
| 11 | -9.24068E-07 | 2.464162E-08 |
| 12 | -1.249598E-10 | -1.479305E-12 |
| 13 | -4.326534E-08 | 6.799722E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.56 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.9 deg | 4.6 | mm | 0.092 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
