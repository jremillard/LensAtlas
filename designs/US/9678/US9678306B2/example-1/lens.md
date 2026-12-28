# Miniature camera lens, 5 elements, 3.17 mm, f/2.2

- lens: US9678306B2/example-1
- source: US9678306B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.17
- f_number: 2.2
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 3.17 mm at f/2.2, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.293 | 0.446 | 1.544 / 55.57 | element 1, asphere |
| 3 | 20.487 | 0.058 | air | asphere |
| 4 | 6.832 | 0.19 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.691 | 0.225 | air | asphere |
| 6 | 1.733 | 0.21 | 1.535 / 56.16 | element 3, asphere |
| 7 | 2.201 | 0.166 | air | asphere |
| 8 | infinity | 0.261 | 1.535 / 56.16 | asphere |
| 9 | infinity | 0.224 | air | asphere |
| 10 | -3.429 | 0.38 | 1.544 / 55.57 | element 4, asphere |
| 11 | -0.843 | 0.317 | air | asphere |
| 12 | -6.902 | 0.234 | 1.535 / 56.16 | element 5, asphere |
| 13 | 1.094 | 0.27 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.8561 | -4.781E-02 | 9.036E-02 | -8.704E-01 | 1.169E+00 | 9.202E-01 | -2.958E+00 |
| 3 | 0 | -2.373E-01 | 2.062E+00 | -8.047E+00 | 1.786E+01 | -2.561E+01 | 1.558E+01 |
| 4 | 0 | -5.308E-01 | 3.721E+00 | -1.223E+01 | 2.432E+01 | -3.291E+01 | 2.091E+01 |
| 5 | -14.8 | -1.112E-01 | 1.585E+00 | -3.991E+00 | 6.174E+00 | -6.985E+00 | 4.524E+00 |
| 6 | 0 | -5.203E-01 | 3.145E-01 | -8.58E-01 | 1.775E+00 | -9.456E-01 | 0 |
| 7 | 0 | -2.673E-01 | -5.288E-02 | -1.482E-01 | 3.365E-01 | 0 | 0 |
| 8 | 0 | -3.453E-02 | -2.718E-03 | 3.834E-03 | 0 | 0 | 0 |
| 9 | 0 | -6.055E-02 | -7.635E-02 | -1.785E-02 | 7.015E-02 | 0 | 0 |
| 10 | 0 | 6.395E-02 | -1.783E-02 | -3.625E-02 | -1.039E-01 | 8.263E-02 | 0 |
| 11 | -4.021 | -1.608E-01 | 3.151E-01 | -1.893E-01 | 9.446E-02 | -5.784E-02 | 1.662E-02 |
| 12 | 0 | -2.066E-01 | 6.413E-02 | 2.06E-02 | -1.485E-02 | 3.55E-03 | -3.521E-04 |
| 13 | -8.842 | -1.953E-01 | 1.101E-01 | -5.073E-02 | 1.448E-02 | -2.579E-03 | 2.241E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.17 | mm | 0.0127 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.6 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
