# Miniature camera lens, 5 elements, 5.72 mm, f/2.23

- lens: US10809494B2/example-3
- source: US10809494B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.72
- f_number: 2.23
- half_field_deg: 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 5.72 mm at f/2.23, with a half field of 21.7 degrees.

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
- Half field: 21.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.795 | air | stop |
| 2 | 1.4107 | 1.0513 | 1.544 / 55.86 | element 1, asphere |
| 3 | -71.7884 | 0.2596 | air | asphere |
| 4 | -4.0749 | 0.2307 | 1.661 / 20.37 | element 2, asphere |
| 5 | 4.2563 | 0.2369 | air | asphere |
| 6 | 5.7204 | 0.2486 | 1.661 / 20.37 | element 3, asphere |
| 7 | 6.511 | 1.0976 | air | asphere |
| 8 | -3.5019 | 0.361 | 1.544 / 55.86 | element 4, asphere |
| 9 | -39.3996 | 0.1121 | air | asphere |
| 10 | -27.6266 | 0.7087 | 1.661 / 20.37 | element 5, asphere |
| 11 | -7.8418 | 0.1 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.6589 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.281886E-03 | -5.413496E-03 | 1.159551E-02 | -1.02165E-02 | 3.065112E-03 | 0 | 0 |
| 3 | 0 | 8.966316E-02 | -3.754461E-02 | -1.783811E-02 | 3.702686E-02 | -1.337761E-02 | 0 | 0 |
| 4 | 0 | 3.110655E-01 | -4.339445E-01 | 4.099225E-01 | -2.345778E-01 | 2.750695E-01 | -3.059832E-01 | 1.201907E-01 |
| 5 | 0 | 2.23194E-01 | -9.052611E-01 | 4.865994E+00 | -1.915243E+01 | 4.445959E+01 | -5.293218E+01 | 2.560692E+01 |
| 6 | 0 | -1.634227E-01 | -4.140807E-01 | 3.028126E+00 | -1.151734E+01 | 2.479519E+01 | -2.749298E+01 | 1.237773E+01 |
| 7 | 0 | -4.991616E-02 | 3.506411E-04 | 4.740283E-01 | -1.395365E+00 | 2.640006E+00 | -2.461E+00 | 9.565873E-01 |
| 8 | 0 | 1.617039E-02 | -1.193104E-01 | 1.467208E-01 | -7.789456E-02 | 2.200851E-02 | -3.176141E-03 | 1.817583E-04 |
| 9 | 0 | 1.246625E-01 | -2.017638E-01 | 1.218299E-01 | -3.891867E-02 | 7.063161E-03 | -8.916633E-04 | 7.676139E-05 |
| 10 | 0 | 5.786059E-02 | -4.064162E-02 | -2.027872E-02 | 2.920124E-02 | -1.17419E-02 | 2.094047E-03 | -1.419642E-04 |
| 11 | 0 | -4.315439E-02 | 2.024934E-02 | -6.464286E-03 | -1.961362E-03 | 1.919056E-03 | -4.487379E-04 | 3.529453E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.7 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
