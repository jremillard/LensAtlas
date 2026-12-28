# Miniature camera lens, 4 elements, 1.061 mm, f/2.03

- lens: US10185121B2/embodiment-3
- source: US10185121B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.061
- f_number: 2.03
- half_field_deg: 43.43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.061 mm at
f/2.03, with a half field of 43.43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.4333 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.305767779 | 0.201 | 1.642 / 22.455 | element 1, asphere |
| 2 | 1.329560284 | 0.045 | air | asphere |
| 3 | infinity | 0.023 | air | stop |
| 4 | 1.054812356 | 0.397 | 1.535 / 56.27 | element 2, asphere |
| 5 | -0.602811678 | 0.088 | air | asphere |
| 6 | -0.224834837 | 0.184 | 1.642 / 22.455 | element 3, asphere |
| 7 | -0.496338672 | 0.023 | air | asphere |
| 8 | 0.419632545 | 0.318 | 1.545 / 55.961 | element 4, asphere |
| 9 | 0.899069567 | 0.13 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.0396 | -2.445908E-01 | -2.177422E+01 | 3.570553E+02 | -3.269838E+03 | 1.167679E+04 | 7.843112E+02 | -9.156297E+04 |
| 2 | 3.482298 | 1.35577E+00 | -2.266517E+02 | 1.097644E+04 | -3.085488E+05 | 4.933507E+06 | -4.193341E+07 | 1.465722E+08 |
| 4 | -32.4347 | 6.288692E-01 | 2.716222E+01 | -2.225966E+03 | 7.139662E+04 | -2.001435E+06 | 3.646801E+07 | -3.517309E+08 |
| 5 | -1.764073 | -2.600216E+00 | -2.775878E+01 | -6.328229E+02 | 3.032845E+04 | -4.316405E+05 | 3.083394E+06 | -1.14662E+07 |
| 6 | -2.874068 | -5.320507E+00 | -1.269582E+02 | 3.55545E+03 | -2.686599E+04 | 1.927868E+04 | 8.274801E+05 | -4.580403E+06 |
| 7 | -0.9344585 | 2.740511E+00 | -1.093943E+02 | 1.537909E+03 | -8.48305E+03 | 1.224857E+04 | 7.551053E+04 | -3.517635E+05 |
| 8 | -6.238851 | 3.242788E+00 | -8.860837E+01 | 1.015555E+03 | -7.215255E+03 | 3.228479E+04 | -8.71945E+04 | 1.218976E+05 |
| 9 | -1.143021 | 2.78181E+00 | -5.416421E+01 | 4.267513E+02 | -2.104609E+03 | 6.773759E+03 | -1.415336E+04 | 1.843824E+04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 1.332454E+09 | 0 |
| 5 | 1.747793E+07 | 0 |
| 6 | 7.909345E+06 | 0 |
| 7 | 4.406928E+05 | 0 |
| 8 | -4.029357E+04 | -6.02627E+04 |
| 9 | -1.357607E+04 | 4.30583E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.06116 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 26.039 | mm | 0.208 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.78 | mm | 0.00624 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.865 | mm | 0.00692 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.167 | mm | 0.00934 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 26.4132): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
