# Miniature camera lens, 6 elements, 3.93 mm, f/1.7

- lens: US10663695B2/example-6
- source: US10663695B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 1.7
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.93 mm at f/1.7, with a half field of 39 degrees.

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
| 1 | infinity | -0.4479 | air | stop |
| 2 | 1.5581 | 0.6843 | 1.497 / 81.56 | element 1, asphere |
| 3 | 4.9704 | 0.054 | air | asphere |
| 4 | 2.6119 | 0.2568 | 1.661 / 20.37 | element 2, asphere |
| 5 | 2.392 | 0.4992 | air | asphere |
| 6 | -64.7029 | 0.2321 | 1.661 / 20.37 | element 3, asphere |
| 7 | 18.3177 | 0.0376 | air | asphere |
| 8 | -5.5061 | 1.1327 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.3844 | 0.02 | air | asphere |
| 10 | 5.5299 | 0.35 | 1.614 / 25.58 | element 5, asphere |
| 11 | 3.2266 | 0.2881 | air | asphere |
| 12 | 5.6973 | 0.393 | 1.535 / 55.66 | element 6, asphere |
| 13 | 1.3515 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3924 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -9.576577E-04 | 7.597136E-03 | 4.878714E-02 | -1.577285E-01 | 2.124231E-01 | -1.33106E-01 | 3.225283E-02 |
| 3 | 0 | -8.612158E-02 | 1.067812E-01 | 1.950668E-02 | -3.03371E-01 | 4.85657E-01 | -3.528775E-01 | 1.03786E-01 |
| 4 | 0 | -1.128938E-01 | 1.748749E-01 | -2.504269E-01 | 2.207419E-01 | -5.959169E-02 | -7.148393E-02 | 5.693187E-02 |
| 5 | 0 | -1.265846E-02 | -9.918292E-02 | 5.143221E-01 | -1.369087E+00 | 2.015918E+00 | -1.6025E+00 | 5.329208E-01 |
| 6 | 0 | -1.656441E-01 | -1.365393E-01 | 7.598084E-02 | 4.381539E-04 | -2.747268E-01 | 4.115225E-02 | 1.616786E-01 |
| 7 | 0 | -1.525781E-01 | 8.718087E-02 | -3.461927E-01 | 5.95141E-01 | -6.148588E-01 | 3.369072E-01 | -6.152292E-02 |
| 8 | 0 | -1.040185E-02 | 7.032637E-02 | -1.304021E-01 | 1.820369E-01 | -1.261264E-01 | 4.102473E-02 | -5.224471E-03 |
| 9 | -6.862341 | -2.17905E-01 | 1.542568E-01 | -9.560601E-02 | 5.808862E-02 | -1.663503E-02 | 1.151643E-03 | 1.226775E-04 |
| 10 | -1 | 3.686707E-02 | -2.864858E-01 | 2.846573E-01 | -1.617493E-01 | 4.978304E-02 | -7.474335E-03 | 4.29733E-04 |
| 11 | -1 | -6.730511E-03 | -1.998678E-01 | 1.796475E-01 | -8.715998E-02 | 2.496474E-02 | -3.901785E-03 | 2.549957E-04 |
| 12 | 0 | -4.414291E-01 | 2.859566E-01 | -9.28349E-02 | 1.772127E-02 | -2.015461E-03 | 1.26866E-04 | -3.416146E-06 |
| 13 | -7.995719 | -2.16028E-01 | 1.345931E-01 | -4.506725E-02 | 8.691762E-03 | -9.665006E-04 | 5.80006E-05 | -1.467137E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.24 | mm | 0.0648 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
