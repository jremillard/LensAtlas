# Miniature camera lens, 5 elements, 2.731 mm, f/1

- lens: US9983388B2/embodiment-3
- source: US9983388B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.731
- f_number: 1
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.731 mm at
f/1, with a half field of 42.5 degrees.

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
- Half field: 42.4993 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.210307662 | 4.83 | 1.565 / 58 | element 1, asphere |
| 2 | 1.627501875 | 11.405 | air | asphere |
| 3 | infinity | -0.92 | air | stop |
| 4 | 5.214451138 | 2.183 | 1.565 / 54.5 | element 2, asphere |
| 5 | -5.893691842 | 1.59 | air | asphere |
| 6 | -34.6676641 | 0.692 | 1.661 / 20.4 | element 3, asphere |
| 7 | 2.653668433 | 0.119 | air | asphere |
| 8 | 3.309623308 | 2.323 | 1.565 / 58 | element 4, asphere |
| 9 | -8.338823743 | 0.05 | air | asphere |
| 10 | 5.233494662 | 1.859 | 1.565 / 58 | element 5, asphere |
| 11 | -11.47177344 | 0.45 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 23.89 |  |
| 13 | infinity | 0.936 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.387351 | 5.045807E-04 | -1.070464E-05 | 3.374693E-08 | -1.083787E-11 |
| 2 | -1.10734 | 9.119149E-03 | -1.866239E-04 | 2.588819E-05 | -1.366709E-06 |
| 4 | -1.711023 | 1.461953E-03 | 1.159809E-05 | 4.261548E-07 | 8.124779E-08 |
| 5 | -0.7357026 | 4.530981E-03 | -3.476671E-04 | 2.352257E-05 | -6.807276E-07 |
| 6 | 26.11352 | -6.644808E-03 | 6.50037E-04 | -1.127676E-04 | 5.698622E-06 |
| 7 | -4.645236 | 3.928777E-05 | 8.369361E-05 | -1.343127E-05 | -5.767948E-07 |
| 8 | -5.972399 | 2.467368E-03 | -1.739035E-04 | 2.819731E-06 | 2.419965E-07 |
| 9 | 1.316108 | 1.592421E-03 | -1.311723E-04 | -4.208296E-05 | 4.910059E-06 |
| 10 | 1.136929 | -1.037582E-03 | 1.997006E-04 | -7.836725E-06 | 6.53289E-07 |
| 11 | 3.999937 | 2.170865E-03 | 1.061742E-03 | -3.716442E-05 | 2.319439E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7306 | mm | 0.0109 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.15 | mm | 0.0652 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.25 | mm | 0.042 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.61 | mm | 0.0529 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- **Doubtful value** `f_element3` (calculated -3.70186): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 0.9% difference for
  high-dispersion glass).
