# Miniature camera lens, 5 elements, 3.868 mm

- lens: US10120167B2/embodiment-1
- source: US10120167B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.868
- f_number: not given
- half_field_deg: 36.17
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Optical camera lens". It has
5 elements and 10 aspheric surfaces. The focal length is 3.868 mm, with a half field of 36.17
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.215 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 1.61.
- Half field: 36.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.336 | 0.617 | 1.5441 / 56.04 | element 1, asphere |
| 2 | 7.448 | 0.043 | air | asphere |
| 3 | -18.714 | 0.26 | 1.651 / 21.51 | element 2, asphere |
| 4 | 6.151 | 0.314 | air | asphere |
| 5 | -38.944 | 0.145 | 1.689 / 31.3 | element 3, asphere |
| 6 | 1752.384 | 0.443 | air | asphere |
| 7 | -4.512 | 0.737 | 1.5441 / 56.04 | element 4, asphere |
| 8 | -1.057 | 0.32 | air | asphere |
| 9 | -3.472 | 0.397 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.535 | 0.346 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.595 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.67416 | 3.3229E-02 | 1.1547E-02 | 1.4304E-02 | -4.6353E-02 | -2.4386E-03 | 6.3228E-02 | -6.9968E-02 |
| 2 | 57.384 | -1.6641E-01 | 2.243E-01 | -1.7144E-01 | -5.0403E-02 | -3.618E-02 | -1.1004E-02 | 5.4976E-02 |
| 3 | 260.3 | -4.6536E-02 | 3.1377E-01 | -2.6378E-01 | 7.935E-02 | 5.4462E-02 | -2.4104E-01 | 2.2169E-01 |
| 4 | 34.087 | 6.0009E-02 | 2.394E-01 | -2.3706E-01 | -1.0315E-02 | 2.2101E-01 | 5.1768E-01 | -7.5282E-01 |
| 5 | 2127.6 | -2.4523E-01 | -3.6831E-02 | 1.5816E-01 | -7.174E-01 | 2.8659E-01 | 1.6794E+00 | -1.7485E+00 |
| 6 | -71.08 | -1.9318E-01 | -1.7759E-02 | 2.7535E-02 | -8.0542E-02 | -4.2876E-02 | 3.3456E-01 | -1.9639E-01 |
| 7 | 2.0917 | 1.409E-03 | -7.2538E-03 | 2.7686E-02 | -4.4953E-02 | 2.6438E-02 | -3.209E-03 | -1.0495E-03 |
| 8 | -3.4792 | -5.7393E-02 | 2.2348E-02 | 2.0871E-02 | -1.4505E-02 | 2.3879E-03 | 4.2488E-04 | -1.3587E-04 |
| 9 | -26.101 | -1.1734E-01 | 4.8301E-02 | -8.7387E-03 | 7.6738E-04 | -2.7024E-06 | -3.5068E-06 | 3.5564E-09 |
| 10 | -10.221 | -7.3911E-02 | 2.6388E-02 | -7.0018E-03 | 9.5921E-04 | -2.959E-05 | -8.5802E-06 | 7.9222E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.868 | mm | 0.0155 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop, field and focal length were added in the second check from the tables and the text of the
  patent. The table gives 3.876 mm with the d line indices; the printed 3.868 mm fits light of about
  550 nm, for which the index is higher, and the printed focal lengths of the lenses differ in the
  same way.
