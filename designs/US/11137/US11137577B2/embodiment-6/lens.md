# Miniature camera lens, 6 elements, 5.59 mm, f/2.49

- lens: US11137577B2/embodiment-6
- source: US11137577B2
- example: Embodiment 6, TABLE-US-00020 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.59
- f_number: 2.49
- half_field_deg: 26.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.59 mm at f/2.49, with a half field of 26.6 degrees.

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
- Half field: 26.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.505 | air | stop |
| 2 | 1.521 | 0.778 | 1.545 / 56.1 | element 1, asphere |
| 3 | -19.396 | 0.161 | air | asphere |
| 4 | -7.114 | 0.15 | 1.614 / 26 | element 2, asphere |
| 5 | 3.625 | 0.366 | air | asphere |
| 6 | infinity | 0.267 | air |  |
| 7 | 143.043 | 0.2 | 1.688 / 18.7 | element 3, asphere |
| 8 | -97.498 | 1.186 | air | asphere |
| 9 | 3.095 | 0.468 | 1.544 / 56 | element 4, asphere |
| 10 | 1.762 | 0.25 | air | asphere |
| 11 | 99.818 | 0.355 | 1.66 / 20.4 | element 5, asphere |
| 12 | -200 | 0.036 | air | asphere |
| 13 | 16.656 | 0.44 | 1.688 / 18.7 | element 6, asphere |
| 14 | 10.673 | 0.602 | air | asphere |
| 15 | infinity | 0.08 | 1.517 / 64.2 |  |
| 16 | infinity | 0.051 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.27454 | 1.3479E-02 | -2.9834E-03 | 1.8617E-02 | -1.4957E-02 | 7.2875E-03 | 0 | 0 |
| 3 | -99 | 1.3971E-02 | 4.1519E-02 | -5.6148E-02 | 4.7997E-02 | -1.7961E-02 | 0 | 0 |
| 4 | -67.376 | 1.2816E-02 | 1.5439E-01 | -2.2026E-01 | 1.6673E-01 | -6.2611E-02 | 0 | 0 |
| 5 | -32.452 | 1.0798E-01 | 1.1962E-01 | -2.2891E-01 | 3.799E-01 | -3.0876E-01 | 1.1213E-01 | 0 |
| 7 | 90 | -1.7682E-01 | 1.6418E-01 | -2.7067E-02 | 1.1955E-01 | -1.2271E-01 | 2.9243E-02 | 0 |
| 8 | -99 | -1.5516E-01 | 1.7799E-01 | -6.7291E-02 | 1.1003E-01 | -5.6528E-02 | 0 | 0 |
| 9 | -0.74334 | -1.932E-01 | 3.1852E-02 | -4.0416E-02 | 5.0567E-02 | -2.5815E-02 | 6.1233E-03 | -5.5546E-04 |
| 10 | -8.6006 | -6.4659E-02 | -7.0773E-02 | 9.5263E-02 | -5.4295E-02 | 1.6696E-02 | -2.7565E-03 | 2.0951E-04 |
| 11 | 6.5014 | -8.7915E-02 | 7.7161E-02 | -1.8723E-02 | -7.5584E-03 | 5.4222E-03 | -1.2791E-03 | 1.3923E-04 |
| 12 | -99 | 5.7742E-02 | -3.1135E-02 | 8.0142E-03 | -2.9567E-03 | 8.5514E-04 | -1.1777E-04 | 5.9826E-06 |
| 13 | 35.795 | 3.4839E-02 | -1.058E-02 | 1.1545E-03 | 3.1217E-06 | -8.1698E-06 | 1.7811E-07 | 0 |
| 14 | 0.90876 | -1.1261E-01 | 7.7734E-02 | -2.2879E-02 | 3.537E-03 | -2.8295E-04 | 9.1909E-06 | 0 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | -4.0565E-06 |
| 11 | -5.9078E-06 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.59 | mm | 0.0224 | printed | TABLE-US-00020 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00020 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.89 | mm | 0.0311 | printed | TABLE-US-00020 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 84.3 | mm | 0.674 | printed | TABLE-US-00020 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.58 | mm | 0.0686 | printed | TABLE-US-00020 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 100.94 | mm | 0.808 | printed | TABLE-US-00020 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -44.52 | mm | 0.356 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
