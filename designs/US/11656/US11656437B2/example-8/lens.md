# Wide-angle lens, 6 elements, 0.75 mm

- lens: US11656437B2/example-8
- source: US11656437B2
- example: Example 8, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.75
- f_number: not given
- half_field_deg: 83
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging system
including six lenses of −−++−+ refractive powers". It has 6 elements and 10 aspheric surfaces. The
focal length is 0.75 mm, with a half field of 83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 83.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.2316 | 0.6 | 1.74 / 52.3 | element 1 |
| 2 | 1.7007 | 0.3029 | air |  |
| 3 | 2.6015 | 0.35 | 1.54 / 56.1 | element 2, asphere |
| 4 | 0.5263 | 0.4771 | air | asphere |
| 5 | 6.62 | 0.6799 | 1.62 / 23.5 | element 3, asphere |
| 6 | -10.6213 | 0.1053 | air | asphere |
| 7 | infinity | 0.071 | air | stop in the patent, stop |
| 8 | 0.7816 | 0.6309 | 1.54 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -0.826 | 0.03 | air | 8 in the patent, asphere |
| 10 | -3.0497 | 0.26 | 1.65 / 19.2 | 9 in the patent, element 5, asphere |
| 11 | 1.0958 | 0.1266 | air | 10 in the patent, asphere |
| 12 | 0.93 | 0.4072 | 1.54 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 8.2264 | 0.057 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.6902 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.1689 | 3.2367E-03 | -7.9475E-02 | 5.1288E-02 | -1.0865E-02 | 0 | 0 | 0 |
| 4 | -0.8837 | 6.0676E-01 | -1.6495E+00 | 1.4924E+01 | -6.1757E+01 | 1.4455E+02 | -1.4541E+02 | 0 |
| 5 | 99 | -4.6627E-01 | -1.9803E-01 | 3.3472E-01 | 0 | 0 | 0 | 0 |
| 6 | -89.7006 | -1.1743E+00 | 3.5573E+00 | -7.3212E+00 | 2.628E+01 | -8.4889E+01 | 1.2472E+02 | 0 |
| 8 | -2.9818 | -4.2915E-01 | 2.9737E+00 | -1.4947E+01 | 3.3937E+01 | -2.1808E+01 | 0 | 0 |
| 9 | 0.2602 | -1.114E+00 | 8.2859E+00 | -2.5108E+01 | 3.3639E+01 | -9.3135E-01 | 0 | 0 |
| 10 | 19.1146 | -2.3098E+00 | 1.1015E+01 | -4.5823E+01 | 2.0708E+02 | -7.8852E+02 | 1.8199E+03 | -1.7271E+03 |
| 11 | -7.0938 | -1.0464E+00 | 4.9497E+00 | -1.8958E+01 | 7.0059E+01 | -1.7736E+02 | 2.4061E+02 | -1.3507E+02 |
| 12 | -14.3684 | 9.8219E-01 | -7.5473E+00 | 3.3647E+01 | -1.0377E+02 | 2.0097E+02 | -2.1889E+02 | 1.0188E+02 |
| 13 | 99 | -6.3194E-02 | -2.4286E-01 | -2.7122E-01 | 3.8695E-01 | -1.8716E-01 | 2.4297E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.75 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.29 | mm | 0.0103 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.48 | mm | 0.0518 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.86 | mm | 0.00688 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.19 | mm | 0.00952 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.89 | mm | 0.0151 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element1` (calculated -3.67048): two-decimal/inconsistent index in the
  table; printed focal length needs a higher index than 1.74.
- **Doubtful value** `f_element3` (calculated 6.67849): two-decimal/inconsistent index in the table;
  printed focal length needs a higher index than 1.62 (6.48 vs 6.68).
- **Doubtful value** `f_element5` (calculated -1.21031): two-decimal/inconsistent index in the
  table; printed focal length needs a higher index than 1.65.
