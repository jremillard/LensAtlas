# Miniature camera lens, 6 elements, 6.04 mm, f/1.8

- lens: US10520704B2/embodiment-9
- source: US10520704B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.04
- f_number: 1.8
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.04 mm at f/1.8, with a half field of 28.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8 | 1.2 | 1.545 / 56 | element 1, asphere |
| 2 | 3.043 | 1.962 | air | asphere |
| 3 | -2.474 | 0.8 | 1.639 / 23.5 | element 2, asphere |
| 4 | -3.409 | 0.1 | air | asphere |
| 5 | 10.712 | 2.411 | 1.544 / 55.9 | element 3, asphere |
| 6 | -35.213 | -0.143 | air | asphere |
| 7 | infinity | 1.054 | air | stop |
| 8 | 6.094 | 3.654 | 1.534 / 55.9 | element 4, asphere |
| 9 | -9.957 | 0.1 | air | asphere |
| 10 | 9.196 | 2.666 | 1.534 / 55.9 | element 5, asphere |
| 11 | -3.988 | 0.207 | air | asphere |
| 12 | -2.436 | 1.127 | 1.639 / 23.5 | element 6, asphere |
| 13 | -12.932 | 2 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.868 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.5869 | -2.3319E-03 | -1.4867E-04 | 2.6688E-05 | -3.9745E-07 |
| 2 | -0.64134 | -3.3315E-03 | -2.4685E-04 | -1.886E-05 | 3.5289E-06 |
| 3 | -3.261 | -1.1135E-03 | -3.9643E-04 | -1.0015E-04 | 3.6339E-06 |
| 4 | -3.5607 | 4.3997E-03 | -4.115E-04 | 3.4911E-05 | -7.531E-07 |
| 5 | 9.9803 | -3.5082E-03 | 5.5148E-04 | -1.7246E-05 | -6.3415E-07 |
| 6 | 15.706 | -6.2278E-03 | 5.6181E-04 | -3.4334E-05 | 3.132E-06 |
| 8 | -1.103 | -1.274E-03 | -7.7428E-05 | 1.573E-05 | -2.9141E-07 |
| 9 | -13.885 | -3.8612E-03 | 4.0325E-04 | -1.2938E-05 | 4.1059E-07 |
| 10 | -15.131 | -2.4867E-03 | 5.6567E-05 | 4.699E-05 | -4.0147E-06 |
| 11 | -8.8143 | -1.0797E-02 | 1.1472E-03 | -5.7469E-05 | 8.1261E-07 |
| 12 | -4.2539 | -1.1083E-03 | -1.9023E-04 | 4.3262E-05 | -9.8505E-07 |
| 13 | -99 | 1.1093E-02 | -1.4429E-03 | 1.2349E-04 | -2.8472E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.04 | mm | 0.0242 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.86 | mm | 0.0789 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.2 | mm | 0.17 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.39 | mm | 0.123 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.69 | mm | 0.0615 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.91 | mm | 0.0393 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
