# Miniature camera lens, 5 elements, 4.02 mm, f/2.4

- lens: US9678310B2/example-2
- source: US9678310B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- f_number: 2.4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.02 mm at f/2.4, with a half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.29 | air | stop |
| 2 | 1.266094 | 0.672786 | 1.544884 / 54.87 | element 1, asphere |
| 3 | -151.018032 | 0.030338 | air | asphere |
| 4 | -441.388916 | 0.240335 | 1.613946 / 25.3 | element 2, asphere |
| 5 | 2.717418 | 0.554476 | air | asphere |
| 6 | 6.431903 | 0.098014 | 1.544884 / 54.87 | element 3, asphere |
| 7 | 18.042506 | 0.648699 | air | asphere |
| 8 | -2.378787 | 0.361894 | 1.633506 / 23.63 | element 4, asphere |
| 9 | -2.916855 | 0.163203 | air | asphere |
| 10 | 2.379858 | 0.409109 | 1.544884 / 54.87 | element 5, asphere |
| 11 | 1.22599 | 0.171307 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.48394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -13.546683 | -2.0041001E-02 | 8.6320095E-01 | -2.9687864E-01 | -2.5818222E+00 | 5.1200952E+00 | -4.8728445E+00 | 4.557354E+00 |
| 3 | -63866451 | -8.8479843E-03 | -6.4169722E-02 | 1.328502E-02 | -8.866557E-01 | 3.4085238E+00 | -3.5149634E+00 | -6.9741276E-01 |
| 4 | 224707.38 | 3.8738636E-02 | -3.0129213E-01 | 1.9466058E-01 | 1.4344934E+00 | -4.5521078E+00 | 7.1187545E+00 | -6.1302094E+00 |
| 5 | 3.4852098 | 9.7704874E-02 | -5.1831249E-01 | 1.598544E+00 | -1.6955204E+00 | -1.487436E+00 | 6.5948462E+00 | -7.1375197E+00 |
| 6 | -85.496409 | 1.2466183E-02 | 8.880882E-02 | -1.5849718E+00 | 3.3974575E+00 | -2.2867433E+00 | -2.3581269E+00 | 4.5915662E+00 |
| 7 | 88.779349 | 7.3567526E-02 | -4.4257981E-01 | 4.1835366E-01 | -4.2270092E-01 | 7.1109144E-01 | -1.0563681E+00 | 8.0860025E-01 |
| 8 | -10.719832 | 7.6862426E-01 | -2.5920829E+00 | 4.0456408E+00 | -3.3570112E+00 | 1.4653598E+00 | -2.605126E-01 | -7.241068E-01 |
| 9 | -1.1522838 | -4.1481437E-01 | 6.0247471E-01 | 8.5552085E-01 | -4.0439369E+00 | 6.0501328E+00 | -4.0794704E+00 | 4.5573227E-01 |
| 10 | -669.18911 | -2.602984E-01 | 2.7017015E-01 | -5.296936E-01 | 5.1395184E-01 | -1.4671011E-01 | -7.7832188E-02 | 7.2591237E-03 |
| 11 | -4.2956928 | 4.6365066E-02 | -1.1736117E+00 | 2.7424446E+00 | -3.5662791E+00 | 2.5522401E+00 | -5.8974927E-01 | -4.1209643E-01 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -2.9231769E+00 | -4.9030421E+00 | 8.7072644E+00 | 2.2065169E+00 | -1.2733195E+01 | 9.4659592E+00 | -2.3930643E+00 |
| 3 | 1.5395929E+00 | 1.8327304E+00 | -2.0865169E-01 | -5.0269022E+00 | 4.2580693E+00 | -1.4139627E-01 | -6.9516215E-01 |
| 4 | 5.5764031E+00 | -1.3422099E+01 | 2.1410176E+01 | -1.450741E+01 | -1.7254451E+00 | 8.5122925E+00 | -3.7595037E+00 |
| 5 | 1.6899587E-01 | 1.3365746E+01 | -2.3684995E+01 | 1.9389845E+01 | -1.1630677E+01 | 9.9051184E+00 | -4.7152887E+00 |
| 6 | -6.4550741E-01 | -2.7520832E+00 | 8.7646059E-01 | 1.0946236E+00 | -2.8524021E-01 | -4.4273006E-01 | 1.8228365E-01 |
| 7 | 8.4524672E-01 | -1.9182657E+00 | 6.0526646E-02 | 2.360854E+00 | -2.1787786E+00 | 7.4005688E-01 | -8.1801266E-02 |
| 8 | 1.7154157E+00 | -1.4975887E+00 | 2.2671012E-01 | 5.9375322E-03 | 8.7347247E-01 | -9.5422498E-01 | 2.9178978E-01 |
| 9 | 8.5557936E-01 | -2.6728092E-01 | -1.493167E-01 | 1.0069879E-01 | 1.7219549E-02 | -5.3428722E-02 | 1.9941941E-02 |
| 10 | 4.4414319E-02 | 1.1539501E-02 | -3.2936281E-02 | 1.3881989E-02 | -2.9993178E-03 | 8.929276E-04 | -1.8308586E-04 |
| 11 | 2.5474436E-01 | 9.1290136E-03 | -7.3661116E-03 | -3.4038453E-02 | 2.3396624E-02 | -6.0983398E-03 | 5.9611963E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.0161 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
