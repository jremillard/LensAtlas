# Miniature camera lens, 5 elements, 5.54 mm, f/2.15

- lens: US10809494B2/example-4
- source: US10809494B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 2.15
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 5.54 mm at f/2.15, with a half field of 22.3 degrees.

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
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.795 | air | stop |
| 2 | 1.4113 | 1.0527 | 1.544 / 55.86 | element 1, asphere |
| 3 | -64.265 | 0.2628 | air | asphere |
| 4 | -3.9941 | 0.2225 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.7286 | 0.2182 | air | asphere |
| 6 | 5.448 | 0.2577 | 1.661 / 20.37 | element 3, asphere |
| 7 | 9.1432 | 1.1014 | air | asphere |
| 8 | -3.5669 | 0.3305 | 1.544 / 55.86 | element 4, asphere |
| 9 | -54.1212 | 0.1004 | air | asphere |
| 10 | -52.2408 | 0.6653 | 1.661 / 20.37 | element 5, asphere |
| 11 | -8.4265 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.6707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.430144E-03 | -5.385009E-03 | 1.170417E-02 | -1.018934E-02 | 3.000705E-03 | 0 | 0 |
| 3 | 0 | 8.924638E-02 | -3.766936E-02 | -1.79072E-02 | 3.700499E-02 | -1.340532E-02 | 0 | 0 |
| 4 | 0 | 3.116414E-01 | -4.334775E-01 | 4.098565E-01 | -2.358896E-01 | 2.729725E-01 | -3.069008E-01 | 1.232619E-01 |
| 5 | 0 | 2.221285E-01 | -9.047098E-01 | 4.86138E+00 | -1.916294E+01 | 4.444948E+01 | -5.292252E+01 | 2.568024E+01 |
| 6 | 0 | -1.610874E-01 | -4.166531E-01 | 3.021672E+00 | -1.1526E+01 | 2.479192E+01 | -2.747868E+01 | 1.241259E+01 |
| 7 | 0 | -5.299219E-02 | 6.263363E-04 | 4.710055E-01 | -1.396879E+00 | 2.637947E+00 | -2.53E+00 | 9.621729E-01 |
| 8 | 0 | 1.603897E-02 | -1.192005E-01 | 1.467499E-01 | -7.789109E-02 | 2.200849E-02 | -3.176635E-03 | 1.814586E-04 |
| 9 | 0 | 1.258225E-01 | -2.019386E-01 | 1.21866E-01 | -3.890232E-02 | 7.06808E-03 | -8.902697E-04 | 7.714677E-05 |
| 10 | 0 | 5.691534E-02 | -4.074627E-02 | -2.030598E-02 | 2.919646E-02 | -1.17425E-02 | 2.094071E-03 | -1.419205E-04 |
| 11 | 0 | -4.341982E-02 | 2.009667E-02 | -6.464951E-03 | -1.960265E-03 | 1.918933E-03 | -4.488955E-04 | 3.522503E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.0222 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.3 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
