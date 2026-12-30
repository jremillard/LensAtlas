# Miniature camera lens, 4 elements, 4.24 mm, f/2.6

- lens: US8531780B2/embodiment-2
- source: US8531780B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 2.6
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.26 mm at f/2.6, with a
half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.64261 | 0.666 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.8686 | 1.728 | air | asphere |
| 3 | 2.46949 | 0.849 | 1.544 / 55.9 | element 2, asphere |
| 4 | -6.0861 | 0.05 | air | asphere |
| 5 | infinity | 0.733 | air | stop |
| 6 | 6.6092 | 0.328 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.29033 | 0.216 | air | asphere |
| 8 | -18.8929 | 0.78 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.95355 | 2.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.4 | 1.517 / 64.2 |  |
| 13 | infinity | 0.858 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.33264 | 7.34329E-03 | -6.4145E-03 | 1.44032E-05 | 7.12716E-05 | -2.93603E-06 | 0 | 0 |
| 2 | -0.945681 | 4.70719E-02 | -1.27961E-02 | 3.36768E-03 | -1.92687E-03 | -8.76364E-04 | 2.25838E-04 | 0 |
| 3 | -0.743492 | 1.72297E-02 | 1.01582E-02 | -8.29258E-03 | 6.73649E-03 | -1.92479E-03 | 2.4422E-04 | -3.06762E-05 |
| 4 | 17.5147 | -2.88376E-03 | 1.08313E-02 | 4.09024E-05 | 1.81848E-03 | -5.32333E-05 | -6.53622E-05 | 1.09514E-05 |
| 6 | -1 | -2.35377E-01 | 8.49848E-02 | -3.69112E-02 | 1.3682E-02 | -9.97343E-03 | 4.66106E-03 | -9.38111E-04 |
| 7 | -11.5455 | -1.16843E-01 | 3.49282E-02 | 2.60589E-03 | -6.20284E-03 | 2.02846E-03 | -3.64836E-05 | -7.14048E-05 |
| 8 | -1 | 1.26862E-02 | -6.39716E-03 | 1.76737E-02 | -5.3347E-03 | -7.89141E-04 | 6.49125E-04 | -9.96671E-05 |
| 9 | -0.612172 | 1.43653E-02 | 6.54886E-03 | 1.25424E-03 | 5.5192E-03 | -2.6266E-03 | 4.60386E-04 | -4.91599E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.0256 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of the four elements follow from the table to all digits, but the
  printed focal length of the whole lens is 0.4 to 0.9 % longer than the calculated one in
  embodiments 2 to 5 alike. The patent must mean something slightly different.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
