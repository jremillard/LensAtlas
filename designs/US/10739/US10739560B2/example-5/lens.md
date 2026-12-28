# Wide-angle lens, 6 elements, 2.68 mm, f/1.82

- lens: US10739560B2/example-5
- source: US10739560B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 1.82
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and 12
aspheric surfaces. The focal length is 2.68 mm at f/1.82, with a half field of 49.9 degrees.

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
- Half field: 49.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.6783 | 0.4204 | 1.6142 / 25.577 | element 1, asphere |
| 2 | -2.6427 | 0.02 | air | asphere |
| 3 | 1.3527 | 0.2641 | 1.6607 / 20.365 | element 2, asphere |
| 4 | 1.0274 | 0.2358 | air | asphere |
| 5 | infinity | 0.1152 | air | stop |
| 6 | 3.3397 | 0.62 | 1.5348 / 55.664 | element 3, asphere |
| 7 | -1.905 | 0.3908 | air | asphere |
| 8 | -1.1077 | 0.3 | 1.6607 / 20.365 | element 4, asphere |
| 9 | -2.2738 | 0.03 | air | asphere |
| 10 | -1.3961 | 0.3849 | 1.5443 / 55.865 | element 5, asphere |
| 11 | -1.5019 | 0.02 | air | asphere |
| 12 | 1.0706 | 0.88 | 1.5348 / 55.664 | element 6, asphere |
| 13 | 1.3446 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.198 |  |
| 15 | infinity | 0.5963 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.763891E-01 | -1.70808E-01 | 1.668915E-01 | -1.153057E-01 | 5.062372E-02 | -1.24905E-02 | 1.30558E-03 |
| 2 | -1 | 3.35957E-01 | -4.853198E-01 | 6.279517E-01 | -5.696096E-01 | 3.275293E-01 | -1.065001E-01 | 1.484487E-02 |
| 3 | 0 | -2.977206E-01 | 4.7827E-01 | -1.730987E+00 | 3.731013E+00 | -4.837674E+00 | 3.460509E+00 | -1.024471E+00 |
| 4 | 0 | -7.316771E-01 | 2.349537E+00 | -1.061686E+01 | 3.41357E+01 | -6.841691E+01 | 7.536161E+01 | -3.344554E+01 |
| 6 | 0 | -2.236595E-02 | 1.707712E-02 | -6.624418E-01 | 2.824043E+00 | -7.273301E+00 | 8.793461E+00 | -3.799552E+00 |
| 7 | 0.5068538 | -1.64937E-01 | 5.129118E-02 | -1.025262E-01 | -8.737474E-01 | 3.007893E+00 | -4.037129E+00 | 2.01863E+00 |
| 8 | 0 | -8.640003E-01 | 2.647624E+00 | -5.424433E+00 | 8.665834E+00 | -8.094077E+00 | 4.172015E+00 | -9.417358E-01 |
| 9 | -13.45068 | -9.669597E-01 | 3.209783E+00 | -7.210068E+00 | 9.825922E+00 | -7.776085E+00 | 3.380741E+00 | -6.264613E-01 |
| 10 | 0 | 7.982182E-01 | -8.997266E-01 | 4.479297E-01 | 6.665476E-03 | -1.314307E-01 | 5.826676E-02 | -4.313557E-03 |
| 11 | 0 | 8.476812E-02 | 8.003295E-02 | 1.914663E-01 | -5.266481E-01 | 4.565622E-01 | -1.735752E-01 | 2.507036E-02 |
| 12 | -8.770243 | -1.354966E-01 | 1.579885E-02 | 2.570789E-02 | -1.397034E-02 | 3.28322E-03 | -3.897709E-04 | 1.924453E-05 |
| 13 | -0.7471994 | -2.52368E-01 | 1.063391E-01 | -3.87307E-02 | 9.574203E-03 | -1.503917E-03 | 1.339639E-04 | -5.225081E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.9 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
