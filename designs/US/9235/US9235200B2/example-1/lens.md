# Miniature camera lens, 6 elements, 2.848 mm

- lens: US9235200B2/example-1
- source: US9235200B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.848
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.848 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02783 | 0.275 | 1.54492 / 55.89 | element 1, asphere |
| 2 | 1.89038 | 0.141 | air | asphere |
| 3 | infinity | 0.095 | air | stop |
| 4 | 2.77972 | 0.453 | 1.54492 / 55.89 | element 2, asphere |
| 5 | -2.39615 | 0.409 | air | asphere |
| 6 | -1.43864 | 0.275 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 58.41343 | 0.07 | air | asphere |
| 8 | -7.72276 | 0.427 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -3.92244 | 0.07 | air | asphere |
| 10 | 4.38563 | 0.71 | 1.54492 / 55.89 | element 5, asphere |
| 11 | -1.36314 | 0.07 | air | asphere |
| 12 | 1.16982 | 0.4 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 0.60227 | 0.6 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.41916 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.1046985 | 1.3327566E-02 | -1.6199586E-02 | 2.5857991E-01 | -4.7483609E-01 | 2.0945147E-01 | 5.3273448E-01 | -9.5433722E-01 |
| 2 | -3.700327 | 2.5621046E-04 | 1.2186468E-01 | 3.4225244E-01 | -5.2389931E-01 | -2.6942337E+00 | 1.2111551E+01 | -1.8418539E+01 |
| 4 | -16.83864 | -2.3845152E-02 | 2.5146253E-01 | -6.5405076E-01 | 1.0449393E+00 | -4.27838E-01 | -1.6620553E+00 | 2.2922988E+00 |
| 5 | 0.4789413 | 6.0356981E-03 | -2.1442925E-01 | -4.0040891E-02 | 1.4500629E-01 | -1.7672528E-01 | -7.8149031E-01 | 1.5861007E+00 |
| 6 | -9.1380447 | -5.4597508E-02 | -9.8739035E-01 | 8.8426112E-01 | -1.2713327E+00 | 6.4920906E-01 | 3.9181128E+00 | -5.9397123E+00 |
| 7 | 41.254146 | -2.153607E-02 | -1.1558674E+00 | 1.9760595E+00 | -1.40655E+00 | 5.4232231E-01 | -1.8547191E-01 | 2.221946E-01 |
| 8 | 24.958748 | -9.1482718E-02 | -1.3889718E-01 | -4.7733001E-01 | 3.1445047E+00 | -3.9735215E+00 | 9.481097E-01 | 1.1331768E+00 |
| 9 | -35.442353 | -2.1977724E-01 | 1.2286109E-01 | -9.2756017E-01 | 1.8749674E+00 | -8.4467615E-01 | -3.2372165E-01 | -3.7500403E-02 |
| 10 | -27.519331 | -1.4132436E-01 | -1.1315821E-01 | -3.7769555E-02 | 2.665578E-01 | -4.8855664E-03 | -1.3456931E-01 | -5.1790169E-02 |
| 11 | -7.6947146 | -4.9300821E-01 | 8.1013415E-01 | -7.1777867E-01 | 1.5195774E-01 | 1.4615265E-01 | -1.0746826E-02 | -4.2878549E-02 |
| 12 | -4.162982 | -4.8749591E-01 | 1.7238351E-01 | -9.8692367E-02 | 2.3013057E-01 | -1.7521466E-01 | 6.1152159E-02 | -1.0765294E-02 |
| 13 | -4.3340356 | 5.2298086E-02 | -4.6578859E-01 | 4.6367271E-01 | -1.6429131E-01 | -1.6237276E-02 | 2.9525158E-02 | -8.1718577E-03 |

| surface | A10 |
|---|---|
| 1 | 4.3048785E-01 |
| 2 | 1.0612886E+01 |
| 4 | -1.041278E+00 |
| 5 | -1.0803048E+00 |
| 6 | 2.6216086E+00 |
| 7 | -1.4079301E-01 |
| 8 | -5.5915608E-01 |
| 9 | 2.0004461E-01 |
| 10 | 5.9115918E-02 |
| 11 | 8.9008743E-03 |
| 12 | 8.1415369E-04 |
| 13 | 7.5370487E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.848 | mm | 0.0114 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.184 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
