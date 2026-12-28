# Miniature camera lens, 6 elements, 3.81 mm, f/2.35

- lens: US9958645B2/embodiment-6
- source: US9958645B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.35
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.81 mm at f/2.35, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.465 | 0.487 | 1.544 / 56 | element 1, asphere |
| 2 | -100 | -0.03 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | -92.497 | 0.233 | 1.633 / 23.4 | element 2, asphere |
| 5 | 3.494 | 0.297 | air | asphere |
| 6 | 9.353 | 0.317 | 1.544 / 56 | element 3, asphere |
| 7 | 25.741 | 0.349 | air | asphere |
| 8 | -3.854 | 0.3 | 1.583 / 30.2 | element 4, asphere |
| 9 | -9.18 | 0.077 | air | asphere |
| 10 | 2.766 | 0.542 | 1.544 / 56 | element 5, asphere |
| 11 | 2.921 | 0.183 | air | asphere |
| 12 | 1.537 | 0.633 | 1.544 / 56 | element 6, asphere |
| 13 | 1.327 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.60222 | 4.367E-03 | 7.5789E-03 | -5.7965E-02 | -7.052E-02 | 1.0975E-01 | -1.4337E-01 | 0 |
| 2 | 85.952 | -1.5095E-01 | 4.7403E-01 | -1.124E+00 | 1.6291E+00 | -1.6595E+00 | 7.3746E-01 | 0 |
| 4 | -90 | -1.4067E-01 | 8.3802E-01 | -1.8809E+00 | 2.9039E+00 | -2.6733E+00 | 1.1132E+00 | 0 |
| 5 | 4.5965 | -5.3163E-02 | 4.4921E-01 | -9.9246E-01 | 1.8079E+00 | -1.8595E+00 | 8.705E-01 | 0 |
| 6 | -89.073 | -1.4212E-01 | -3.2944E-02 | 1.0634E-01 | -3.4447E-01 | 4.565E-01 | -6.321E-02 | 0 |
| 7 | -62.534 | -1.6575E-01 | 3.1342E-01 | -1.0541E+00 | 1.7968E+00 | -1.835E+00 | 1.0118E+00 | -1.6717E-01 |
| 8 | 6.1864 | -1.7675E-01 | 6.6994E-01 | -9.6952E-01 | 7.0582E-01 | -3.0633E-01 | 5.6119E-02 | 0 |
| 9 | -6.9513 | -3.4704E-01 | 6.3543E-01 | -5.457E-01 | 2.4606E-01 | -5.2953E-02 | 2.7744E-03 | 4.2184E-04 |
| 10 | 1.2681 | -1.5035E-01 | 7.9889E-02 | -1.1264E-01 | 7.5525E-02 | -2.5765E-02 | 4.6998E-03 | -3.8754E-04 |
| 11 | -26.746 | 6.1329E-02 | -6.3873E-02 | 1.3195E-02 | 3.9339E-03 | -3.3845E-03 | 7.9197E-04 | -6.1775E-05 |
| 12 | -2.0816 | -3.9478E-01 | 3.0284E-01 | -1.4365E-01 | 3.9799E-02 | -6.2406E-03 | 5.1651E-04 | -1.7612E-05 |
| 13 | -1.1182 | -3.2041E-01 | 1.8703E-01 | -8.0653E-02 | 2.1788E-02 | -3.4209E-03 | 2.8412E-04 | -9.6181E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.82 | mm | 0.215 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.63 | mm | 0.093 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 42.88 | mm | 0.343 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 285.94 | mm | 2.29 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
