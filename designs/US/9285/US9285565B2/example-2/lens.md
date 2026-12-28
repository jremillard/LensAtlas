# Miniature camera lens, 5 elements, 3.733 mm, f/1.95

- lens: US9285565B2/example-2
- source: US9285565B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.733
- f_number: 1.95
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.733 mm at f/1.95, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.41353 | 0.632 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -11.40933 | 0.097 | air | asphere |
| 4 | -1.93387 | 0.25 | 1.6335 / 23.62 | element 2, asphere |
| 5 | -5.05338 | 0.328 | air | asphere |
| 6 | 11.34348 | 0.263 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 8.61779 | 0.386 | air | asphere |
| 8 | -1.92616 | 0.502 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.07069 | 0.431 | air | asphere |
| 10 | 7.92217 | 0.36 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.26713 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.87107117 | -5.3311195E-02 | 5.6624473E-01 | -2.5071866E+00 | 9.8668543E+00 | -2.8799029E+01 | 4.7723814E+01 | -2.1507844E+01 |
| 3 | 5.6447224 | 5.1173052E-01 | -7.9752627E+00 | 5.3295148E+01 | -1.7114481E+02 | 2.5171517E+02 | -7.022019E+00 | -5.8715639E+02 |
| 4 | -3.5033952 | 3.5649595E-01 | 3.9291642E-01 | 7.2420888E-01 | -1.6792248E+01 | 4.9255642E+01 | -3.6005053E+01 | -6.1233767E+01 |
| 5 | 9.000007 | 3.2838932E-01 | 7.0484774E-01 | -3.1911573E+00 | 5.3208112E+00 | -5.4526376E+00 | 3.6839704E+00 | -7.5214966E-01 |
| 6 | 3.8278526 | 7.0224444E-02 | -1.2916657E+00 | 4.345954E+00 | -1.3271412E+01 | 4.0980477E+01 | -9.6010817E+01 | 1.1030753E+02 |
| 7 | 8.7505685 | 8.0808474E-02 | -1.2157078E+00 | 4.1256298E+00 | -9.5411968E+00 | 2.2779059E+01 | -5.3616225E+01 | 7.1768601E+01 |
| 8 | 0.1919473 | -4.0945947E-01 | 6.0787615E+00 | -3.1973532E+01 | 8.9196622E+01 | -1.2478724E+02 | 2.3351449E+01 | 1.9663739E+02 |
| 9 | -1.25014949 | 1.8174778E-01 | -2.316764E-01 | -4.7107059E-01 | 5.6916425E+00 | -1.924773E+01 | 3.146686E+01 | -2.5816661E+01 |
| 10 | 4.4387985 | -2.49238E-01 | 3.1144088E-02 | 1.261737E-01 | 6.7286034E-02 | -2.430772E-01 | 1.405253E-01 | -1.8155354E-02 |
| 11 | -1.31137825 | -5.9324572E-01 | 4.8090936E-01 | 6.0599769E-02 | -2.9369148E-01 | 1.65429E-01 | -7.4140428E-02 | 1.0030541E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -5.338442E+01 | 6.7643836E+01 | 3.1286664E+01 | -1.0679528E+02 | 7.2200833E+01 | -1.6267877E+01 |
| 3 | 1.1306098E+03 | -1.5176367E+03 | 1.8662661E+03 | -1.7275015E+03 | 9.2088852E+02 | -2.0488939E+02 |
| 4 | 5.1839304E+01 | 2.3031691E+02 | -4.6907059E+02 | 3.3941717E+02 | -8.8846601E+01 | -1.4296505E-01 |
| 5 | 8.520225E-01 | -3.6337246E-01 | -1.7308083E+01 | 4.1228846E+01 | -3.6036028E+01 | 1.1215417E+01 |
| 6 | 1.6420453E+01 | -1.7247297E+02 | 1.2000136E+02 | 6.0111879E+01 | -1.0296197E+02 | 3.3397832E+01 |
| 7 | -2.1109565E+01 | -4.7003498E+01 | 2.0162077E+01 | 5.4566301E+01 | -5.8133333E+01 | 1.7023659E+01 |
| 8 | -2.93847E+02 | 1.4601335E+02 | 3.400009E+01 | -6.3442271E+01 | 2.034547E+01 | -1.1410291E+00 |
| 9 | 1.0901298E+01 | -9.9862238E+00 | 1.7484629E+01 | -1.4786229E+01 | 5.6931259E+00 | -8.3010325E-01 |
| 10 | 4.5744795E-03 | -2.3026224E-03 | -5.2752358E-03 | 3.3295794E-03 | -5.0248986E-04 | -7.262457E-06 |
| 11 | -9.3323946E-02 | 3.383447E-02 | 4.7517588E-03 | -7.9996271E-03 | 2.4765137E-03 | -2.63927E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.733 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.005 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
