# Miniature camera lens, 6 elements, 4.144 mm, f/1

- lens: US10564400B2/embodiment-1
- source: US10564400B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.144
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.144 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.829 | 0.313 | 1.707 / 56.3 | element 1, asphere |
| 2 | 2.2 | 0.248 | air | asphere |
| 3 | 2.842 | 0.405 | 1.7048 / 56.8 | element 2, asphere |
| 4 | 5.048 | 0.317 | air | asphere |
| 5 | 15.614 | 0.307 | 1.6112 / 21 | element 3, asphere |
| 6 | 15.498 | 0.199 | air | asphere |
| 7 | -2.867 | 0.551 | 1.53 / 70 | element 4, asphere |
| 8 | -1.473 | 0.048 | air | asphere |
| 9 | -1.797 | 0.249 | 1.614 / 25.6 | element 5, asphere |
| 10 | -8.03 | 0.211 | air | asphere |
| 11 | 1.373 | 0.904 | 1.5241 / 43.32 | element 6, asphere |
| 12 | 1.606 | 0.743 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.721 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.47137 | -1.7181619E-02 | 7.733177E-03 | -1.1400455E-02 | 1.334309E-02 | -9.900682E-03 | 3.134459E-03 | -3.55912E-04 |
| 2 | 0.52515 | -2.6105622E-02 | -2.318567E-03 | 8.124999E-03 | -1.280706E-03 | -1.3022583E-02 | 8.18152E-03 | -1.530936E-03 |
| 3 | -7.3093 | 4.510863E-03 | -3.833963E-02 | 3.269011E-03 | 3.7087199E-02 | -7.1955187E-02 | 3.3393549E-02 | -2.875019E-03 |
| 4 | 12.054 | -5.6946547E-02 | -3.0173308E-02 | -3.5619426E-02 | 5.9416211E-02 | -6.7238207E-02 | 2.782825E-02 | -1.445208E-03 |
| 5 | 0 | -8.3578444E-02 | -3.5575375E-02 | -6.0592176E-02 | -7.492772E-03 | 2.8065076E-02 | 3.562889E-03 | -2.26018E-03 |
| 6 | 0 | -4.7923024E-02 | 3.7424835E-02 | -1.4009273E-01 | 1.529791E-01 | -8.7290183E-02 | 2.0999744E-02 | 2.47361E-06 |
| 7 | 3.2634 | -4.6912062E-02 | 5.114375E-02 | 7.5117789E-02 | -5.6439929E-02 | -1.139295E-02 | 2.0901991E-02 | -4.407813E-03 |
| 8 | -0.31995 | 7.363048E-03 | -3.5809622E-02 | 6.1955744E-02 | -3.6520736E-02 | 1.8274701E-02 | -2.882225E-03 | -5.06574E-06 |
| 9 | -12.146 | 1.2272742E-02 | -1.952385E-01 | 3.6124319E-01 | -4.3157231E-01 | 3.016507E-01 | -1.1159027E-01 | 1.6765666E-02 |
| 10 | -13.531 | -1.6041764E-01 | 2.3689603E-01 | -2.5765774E-01 | 1.71374E-01 | -6.3735663E-02 | 1.24E-02 | -9.86E-04 |
| 11 | -9.0882 | -1.6041764E-01 | 3.112275E-02 | -2.2309E-03 | -2.711E-04 | 1.39E-05 | 7.62E-06 | 0 |
| 12 | -4.7418 | -1.0887968E-01 | 1.6534044E-02 | -2.962536E-03 | 3.19191E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.144 | mm | 0.0166 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
