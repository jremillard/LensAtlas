# Miniature camera lens, 6 elements, 3.9 mm, f/1.7

- lens: US10663695B2/example-2
- source: US10663695B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 1.7
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.9 mm at f/1.7, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4019 | air | stop |
| 2 | 1.635 | 0.7292 | 1.544 / 55.86 | element 1, asphere |
| 3 | 5.7021 | 0.0251 | air | asphere |
| 4 | 5.2817 | 0.21 | 1.661 / 20.37 | element 2, asphere |
| 5 | 4.7295 | 0.486 | air | asphere |
| 6 | -10.7171 | 0.52 | 1.661 / 20.37 | element 3, asphere |
| 7 | 53.3091 | 0.053 | air | asphere |
| 8 | -5.0641 | 0.8208 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.3275 | 0.02 | air | asphere |
| 10 | 9.3047 | 0.4402 | 1.614 / 25.58 | element 5, asphere |
| 11 | 3.1645 | 0.2478 | air | asphere |
| 12 | 2.9756 | 0.3982 | 1.535 / 55.66 | element 6, asphere |
| 13 | 1.2591 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.219251E-02 | -1.21277E-01 | 3.701759E-01 | -6.52127E-01 | 6.415483E-01 | -3.353906E-01 | 6.916489E-02 |
| 3 | 0 | -2.976772E-01 | 5.444987E-01 | -6.287588E-01 | 4.518719E-01 | -2.364737E-01 | 8.961423E-02 | -1.674795E-02 |
| 4 | 0 | -3.056814E-01 | 6.379732E-01 | -8.156447E-01 | 8.136551E-01 | -6.468779E-01 | 3.539939E-01 | -8.341943E-02 |
| 5 | 0 | -3.45255E-02 | -6.735155E-03 | 3.74574E-01 | -8.620695E-01 | 9.230198E-01 | -4.606896E-01 | 7.676398E-02 |
| 6 | 0 | -1.64932E-01 | 3.64591E-01 | -1.771822E+00 | 4.361607E+00 | -6.191618E+00 | 4.638928E+00 | -1.432825E+00 |
| 7 | 0 | -2.494229E-01 | 5.057084E-01 | -6.910521E-01 | 4.768979E-01 | -1.309076E-01 | -1.238421E-02 | 1.095139E-02 |
| 8 | 0 | -2.560977E-01 | 8.167351E-01 | -1.216382E+00 | 1.061007E+00 | -5.317915E-01 | 1.411584E-01 | -1.541334E-02 |
| 9 | -4.564791 | -2.327232E-02 | -1.168705E-01 | 1.748212E-01 | -1.188553E-01 | 5.464838E-02 | -1.503413E-02 | 1.694523E-03 |
| 10 | -1 | 1.542401E-01 | -3.737136E-01 | 3.201396E-01 | -1.690332E-01 | 5.14454E-02 | -8.221265E-03 | 5.506661E-04 |
| 11 | -1 | 1.201724E-02 | -1.418516E-01 | 1.044357E-01 | -4.287407E-02 | 1.059235E-02 | -1.446448E-03 | 8.330305E-05 |
| 12 | 0 | -4.057406E-01 | 2.332138E-01 | -7.129138E-02 | 1.310337E-02 | -1.464649E-03 | 9.236738E-05 | -2.548786E-06 |
| 13 | -6.518657 | -1.934956E-01 | 1.06344E-01 | -3.201358E-02 | 5.728403E-03 | -6.109739E-04 | 3.639795E-05 | -9.473625E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.24 | mm | 0.0648 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
