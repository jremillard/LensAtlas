# Miniature camera lens, 4 elements, 1.756 mm, f/2.037

- lens: US10185121B2/embodiment-6
- source: US10185121B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.756
- f_number: 2.037
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.756 mm at
f/2.04, with a half field of 44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.0016 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.213383203 | 0.287 | 1.535 / 56.27 | element 1, asphere |
| 2 | 10 | 0.217 | air | asphere |
| 3 | -2.85559673 | 0.346 | 1.535 / 56.27 | element 2, asphere |
| 4 | -0.998172253 | 0.186 | air | asphere |
| 5 | -0.334118793 | 0.2 | 1.642 / 22.46 | element 3, asphere |
| 6 | -0.661019123 | 0.037 | air | asphere |
| 7 | 0.546198112 | 0.585 | 1.535 / 56.27 | element 4, asphere |
| 8 | 0.917385213 | 0.224 | air | asphere |
| 9 | infinity | 0.21 | 1.517 / 64.13 |  |
| 10 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.471116 | -4.193161E-02 | 1.009019E+01 | -2.201461E+02 | 2.580737E+03 | -1.846305E+04 | 8.178483E+04 | -2.193929E+05 |
| 2 | 111.6093 | -2.81862E-01 | -1.003995E+00 | 3.28369E+00 | -5.107254E+01 | 3.305739E+02 | -1.21652E+03 | 2.628335E+03 |
| 3 | -12.04415 | -1.264453E+00 | 2.412395E+01 | -5.43659E+02 | 6.905988E+03 | -5.48491E+04 | 2.742621E+05 | -8.374703E+05 |
| 4 | -26.09059 | -1.819177E+00 | -9.07936E+00 | 2.134034E+02 | -2.140849E+03 | 1.248888E+04 | -4.394552E+04 | 9.248099E+04 |
| 5 | -1.581881 | 5.287547E+00 | -9.069676E+01 | 8.401261E+02 | -5.376898E+03 | 2.494689E+04 | -7.947889E+04 | 1.611755E+05 |
| 6 | -2.863839 | -9.649972E-01 | -6.699782E-01 | 1.222315E+01 | -1.696104E+01 | 5.932509E+01 | -3.736859E+02 | 9.333696E+02 |
| 7 | -7.415164 | -4.093109E-01 | 5.927374E-01 | -2.679793E-01 | -1.109103E+00 | 2.514609E+00 | -2.445115E+00 | 1.263917E+00 |
| 8 | -1.609733 | -6.820773E-01 | 1.06111E+00 | -1.308502E+00 | 1.159339E+00 | -7.139962E-01 | 2.93494E-01 | -7.587539E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 3.256033E+05 | -2.049493E+05 |
| 2 | -3.074451E+03 | 1.476865E+03 |
| 3 | 1.429002E+06 | -1.045824E+06 |
| 4 | -1.078529E+05 | 5.370607E+04 |
| 5 | -1.860124E+05 | 9.272207E+04 |
| 6 | -1.025428E+03 | 4.278497E+02 |
| 7 | -3.38695E-01 | 3.732735E-02 |
| 8 | 1.09589E-02 | -6.636031E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.75576 | mm | 0.00702 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.546 | mm | 0.0204 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.687 | mm | 0.0215 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.374 | mm | 0.011 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.623 | mm | 0.013 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
