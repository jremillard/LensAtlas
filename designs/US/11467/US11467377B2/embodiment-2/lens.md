# Miniature camera lens, 4 elements, 1.327 mm, f/2

- lens: US11467377B2/embodiment-2
- source: US11467377B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.327
- f_number: 2
- half_field_deg: 37.49
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.327 mm at
f/2, with a half field of 37.49 degrees.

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
- Half field: 37.495 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air | stop |
| 2 | 0.618467252 | 0.282 | 1.535 / 56.27 | element 1, asphere |
| 3 | 3.416065403 | 0.034 | air | asphere |
| 4 | infinity | 0.117 | air |  |
| 5 | -1.162407401 | 0.266 | 1.535 / 56.27 | element 2, asphere |
| 6 | -0.348828145 | 0.059 | air | asphere |
| 7 | -0.230253772 | 0.19 | 1.642 / 22.46 | element 3, asphere |
| 8 | -0.335439926 | 0.033 | air | asphere |
| 9 | 0.768985307 | 0.179 | 1.642 / 22.46 | element 4, asphere |
| 10 | 0.396082053 | 0.101 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.13 |  |
| 12 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1365642 | 3.107286E-01 | -5.963608E+00 | 1.674859E+02 | -2.923604E+03 | 3.130049E+04 | -1.849124E+05 | 4.504404E+05 |
| 3 | -0.7811687 | 9.618249E-01 | -8.649125E+01 | 3.266812E+03 | -6.758126E+04 | 7.495798E+05 | -4.270347E+06 | 9.766372E+06 |
| 5 | -3.065997 | -3.912598E+00 | 1.503082E+02 | -5.174354E+03 | 9.841179E+04 | -1.114814E+06 | 6.869561E+06 | -1.778629E+07 |
| 6 | -6.081871 | 2.90221E+00 | -9.989074E+01 | 1.513108E+03 | -1.03589E+04 | 4.179823E+04 | -1.76561E+05 | 4.189037E+05 |
| 7 | -5.317767 | 4.792231E+00 | -2.008042E+02 | 3.593136E+03 | -3.596293E+04 | 2.279924E+05 | -8.69211E+05 | 1.384791E+06 |
| 8 | -0.8457929 | 1.528043E+01 | -4.013511E+02 | 6.359907E+03 | -6.020878E+04 | 3.365563E+05 | -1.018504E+06 | 1.278224E+06 |
| 9 | -52.91583 | 5.854545E-01 | -2.569697E+02 | 4.337255E+03 | -3.674555E+04 | 1.741274E+05 | -4.409546E+05 | 4.633543E+05 |
| 10 | -8.086603 | -4.363494E+00 | 6.300384E+00 | 1.193294E+02 | -8.97028E+02 | 2.748052E+03 | -4.041443E+03 | 2.337879E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.327 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.834 | mm | 0.00667 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.91 | mm | 0.0313 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.554 | mm | 0.0124 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
