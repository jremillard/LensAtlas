# Wide-angle lens, 5 elements, 2.71 mm, f/1.82

- lens: US10739560B2/example-1
- source: US10739560B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 1.82
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 12
aspheric surfaces. The focal length is 2.71 mm at f/1.82, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4368 | 1.5443 / 55.865 | asphere |
| 2 | infinity | 0.02 | air | asphere |
| 3 | 1.1789 | 0.2986 | 1.6607 / 20.365 | element 1, asphere |
| 4 | 1.0798 | 0.2649 | air | asphere |
| 5 | infinity | 0.0465 | air | stop |
| 6 | 3.6614 | 0.6661 | 1.5348 / 55.664 | element 2, asphere |
| 7 | -2.0997 | 0.3862 | air | asphere |
| 8 | -1.0976 | 0.25 | 1.6607 / 20.365 | element 3, asphere |
| 9 | -1.7223 | 0.0207 | air | asphere |
| 10 | -1.2441 | 0.4136 | 1.5443 / 55.865 | element 4, asphere |
| 11 | -1.4549 | 0.02 | air | asphere |
| 12 | 1.0336 | 0.857 | 1.5348 / 55.664 | element 5, asphere |
| 13 | 1.2701 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.198 |  |
| 15 | infinity | 0.629 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.797726E-01 | -1.492221E-01 | 1.417201E-01 | -7.913961E-02 | 1.599723E-02 | 5.999273E-03 | -2.750486E-03 |
| 2 | -1 | 1.723351E-01 | -3.832891E-02 | -1.435741E-01 | 2.607346E-01 | -1.942422E-01 | 5.797865E-02 | -4.807202E-03 |
| 3 | 0 | -2.68104E-01 | 2.909194E-01 | -9.814161E-01 | 1.506531E+00 | -1.505163E+00 | 9.761256E-01 | -2.854355E-01 |
| 4 | 0 | -3.850807E-01 | 1.180462E+00 | -6.690402E+00 | 2.407548E+01 | -5.106573E+01 | 5.722652E+01 | -2.384692E+01 |
| 6 | 0 | -2.036931E-02 | 5.557822E-02 | -1.003922E+00 | 4.352207E+00 | -1.063761E+01 | 1.291587E+01 | -5.838213E+00 |
| 7 | 1.40317 | -1.627902E-01 | 3.293751E-02 | -1.29459E-01 | -7.001897E-01 | 2.325505E+00 | -2.743487E+00 | 1.203458E+00 |
| 8 | 0 | -1.075862E+00 | 4.177164E+00 | -1.128232E+01 | 2.112385E+01 | -2.313308E+01 | 1.371548E+01 | -3.419862E+00 |
| 9 | -13.02504 | -8.592702E-01 | 2.769483E+00 | -6.805663E+00 | 1.025397E+01 | -8.726281E+00 | 3.93366E+00 | -7.362971E-01 |
| 10 | 0 | 1.314801E+00 | -3.027174E+00 | 4.844819E+00 | -5.460944E+00 | 4.083692E+00 | -1.77614E+00 | 3.400999E-01 |
| 11 | 0 | 9.599146E-02 | -6.713019E-02 | 2.417825E-01 | -4.299786E-01 | 3.698411E-01 | -1.488675E-01 | 2.357099E-02 |
| 12 | -7.061867 | -1.316273E-01 | 6.960129E-03 | 4.14565E-02 | -2.578706E-02 | 7.259932E-03 | -1.012093E-03 | 5.640213E-05 |
| 13 | -0.7737889 | -2.690929E-01 | 1.201489E-01 | -4.605633E-02 | 1.218458E-02 | -2.084441E-03 | 2.024134E-04 | -8.444662E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.71 | mm | 0.0108 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
