# Miniature camera lens, 5 elements, 2.924 mm, f/2.46

- lens: US9341823B2/example-4
- source: US9341823B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.924
- f_number: 2.46
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.924 mm at f/2.46, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 0.995 | 0.436 | 1.544 / 55.57 | element 1, asphere |
| 3 | 41.133 | 0.046 | air | asphere |
| 4 | -6.09 | 0.21 | 1.639 / 23.25 | element 2, asphere |
| 5 | 4.868 | 0.297 | air | asphere |
| 6 | -22.161 | 0.25 | 1.535 / 55.66 | element 3, asphere |
| 7 | 97.647 | 0.26 | air | asphere |
| 8 | -2.347 | 0.305 | 1.639 / 23.25 | element 4, asphere |
| 9 | -3.103 | 0.067 | air | asphere |
| 10 | 1.167 | 0.54 | 1.535 / 55.66 | element 5, asphere |
| 11 | 0.966 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.537E-02 | 2.478E-01 | -1.793E+00 | 3.638E+00 | -4.291E+00 | -4.355E+00 | 0 |
| 3 | 0 | -1.98E-02 | -2.022E+00 | 1.208E+01 | -4.154E+01 | 6.013E+01 | -2.592E+01 | 0 |
| 4 | -273.8 | 8.902E-02 | -1.174E+00 | 1.112E+01 | -4.127E+01 | 6.352E+01 | -2.292E+01 | 0 |
| 5 | 57.47 | 1.962E-01 | 8.527E-01 | -3.071E+00 | 1.244E+01 | -3.13E+01 | 3.811E+01 | 0 |
| 6 | 0 | -2.985E-01 | 1.223E-01 | -1.066E+01 | 7.831E+01 | -2.544E+02 | 3.999E+02 | -2.538E+02 |
| 7 | 0 | 2.091E-01 | -2.426E+00 | 3.41E+00 | 5.613E+00 | -2.507E+01 | 3.183E+01 | -1.423E+01 |
| 8 | -16.59 | 1.425E+00 | -5.216E+00 | 1.061E+01 | -1.625E+01 | 1.675E+01 | -1.029E+01 | 2.762E+00 |
| 9 | 2.876 | 8.654E-01 | -2.054E+00 | 2.376E+00 | -1.755E+00 | 7.901E-01 | -1.797E-01 | 1.276E-02 |
| 10 | -2.903 | -6.73E-01 | 4.491E-01 | -1.855E-01 | 9.506E-02 | -4.492E-02 | 1.156E-02 | -1.159E-03 |
| 11 | -4.835 | -3.501E-01 | 2.793E-01 | -1.994E-01 | 1.109E-01 | -4.08E-02 | 8.228E-03 | -6.693E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.924 | mm | 0.0117 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
