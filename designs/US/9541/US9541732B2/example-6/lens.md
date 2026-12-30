# Miniature camera lens, 6 elements, 2.56 mm, f/1.95

- lens: US9541732B2/example-6
- source: US9541732B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.56
- f_number: 1.95
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.56 mm at f/1.95, with a half field of 41.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.03 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1771 | 0.3596 | 1.544 / 55.9 | element 1, asphere |
| 2 | 98.0343 | 0.06 | air | asphere |
| 3 | infinity | 0.0538 | air | stop |
| 4 | 47.5033 | 0.1906 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.4202 | 0.1315 | air | asphere |
| 6 | 6.926 | 0.4741 | 1.544 / 55.9 | element 3, asphere |
| 7 | -10.5056 | 0.0677 | air | asphere |
| 8 | -95.2724 | 0.1727 | 1.65 / 21.4 | element 4, asphere |
| 9 | -47.9191 | 0.1986 | air | asphere |
| 10 | 98.3353 | 0.4778 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.9304 | 0.1994 | air | asphere |
| 12 | -1.4548 | 0.2179 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.2366 | 0.25 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1638 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5792343 | 2.6281365E-02 | 6.1121051E-02 | -1.5358872E-01 | 2.7243154E-01 | -3.40305E-01 | 0 | 0 |
| 2 | -49951.694 | 5.5595904E-02 | -8.9145166E-02 | 1.8617757E-01 | -3.690805E-01 | 2.3582241E-01 | 0 | 0 |
| 4 | 3449.851 | 1.0687129E-01 | 9.2223497E-02 | -1.7986487E-01 | 4.4971386E-02 | 4.1784859E-01 | 0 | 0 |
| 5 | -0.71273094 | 1.1093841E-01 | 2.7052165E-01 | 1.9346095E-01 | -1.8564388E+00 | 4.8815814E+00 | 0 | 0 |
| 6 | 110.26853 | -1.2979162E-01 | -2.2013747E-01 | 4.1905457E-01 | -6.6840366E-01 | -5.1648927E-01 | 0 | 0 |
| 7 | 188.04924 | -2.297261E-01 | -2.1764278E-01 | 1.0016369E-01 | -6.6727335E-01 | -1.0563843E-01 | 0 | 0 |
| 8 | 4591.5627 | -4.2864456E-01 | -3.4799313E-01 | 2.6490316E-01 | 7.3999672E-02 | -1.2948185E+00 | 0 | 0 |
| 9 | -2763.8508 | -3.8580736E-01 | -1.4543055E-01 | 8.279084E-02 | 1.203301E-01 | -2.7301405E-01 | 0 | 0 |
| 10 | -172309.49 | -1.3095266E-01 | -2.6064343E-01 | 1.6189501E+00 | -5.430744E+00 | 9.0639357E+00 | -7.6925429E+00 | 2.032723E+00 |
| 11 | -5.130657 | -1.6269217E-01 | 2.0474092E-02 | 5.9619007E-01 | -6.0050001E-01 | -1.6672679E-01 | 3.6323378E-01 | -1.0480502E-01 |
| 12 | -2.6941136 | -5.6759533E-01 | 7.5073136E-01 | -7.0859794E-01 | 2.5086129E-01 | 5.4305135E-02 | 7.7119126E-02 | -8.054111E-02 |
| 13 | -13.871796 | -2.932659E-01 | 3.6435729E-01 | -3.168793E-01 | 1.6974334E-01 | -6.2354568E-02 | 1.4843511E-02 | -1.6336353E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.56 | mm | 0.0102 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.58 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
