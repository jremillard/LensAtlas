# Miniature camera lens, 5 elements, 4.357 mm, f/2.27

- lens: US8908289B2/example-7
- source: US8908289B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.357
- f_number: 2.27
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.357 mm at
f/2.27, with a half field of 28.1 degrees.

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
- Half field: 28.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.7381 | 0.505 | 1.6317 / 23.3 | element 1, asphere |
| 2 | -14.3878 | 0.1 | air | asphere |
| 3 | 1.8321 | 1.352 | 1.586 / 55.5 | element 2, asphere |
| 4 | -11.7833 | -0.009 | air | asphere |
| 5 | infinity | 0.71 | air | stop |
| 6 | -2.0065 | 0.576 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -5.4034 | 0.338 | air | asphere |
| 8 | 2.7493 | 0.696 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 27.7965 | 0.5 | air | asphere |
| 10 | -7.6088 | 0.402 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 2.9915 | 0.505 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.086 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5657449 | 2.300173E-02 | -1.67984E-03 | 1.640051E-04 | -8.423025E-05 | 0 | 0 | 0 |
| 2 | -1.2000086 | 2.733908E-02 | 2.704777E-03 | -4.111544E-04 | -3.900357E-05 | 0 | 0 | 0 |
| 3 | 0 | -5.094552E-03 | 3.344189E-04 | 1.018824E-04 | -7.30317E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.49277E-02 | 3.180139E-03 | 2.491988E-04 | -9.277339E-04 | 0 | 0 | 0 |
| 6 | -0.93999842 | -4.035578E-02 | 7.386463E-02 | -3.297816E-02 | -1.031532E-02 | -9.518441E-02 | 1.619912E-01 | -7.122131E-02 |
| 7 | -0.4324479 | -8.603765E-02 | 1.470359E-01 | -1.087831E-01 | 6.91849E-02 | -2.528967E-02 | -2.642433E-03 | 4.067004E-03 |
| 8 | -0.3631481 | -1.30053E-01 | 7.240746E-02 | -3.88589E-02 | 1.019404E-02 | 1.306541E-03 | -2.39494E-03 | 5.971632E-04 |
| 9 | -0.7277978 | -2.786537E-02 | -1.679106E-02 | 1.55288E-02 | -4.203093E-03 | -1.299921E-03 | 8.7116E-04 | -1.318162E-04 |
| 10 | -36.00001 | -1.5723E-01 | 4.948221E-02 | -2.319088E-03 | -1.312526E-03 | 0 | 0 | 0 |
| 11 | -26.31578 | -7.066601E-02 | 1.343866E-02 | -7.215779E-04 | -1.628118E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.357 | mm | 0.0174 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
