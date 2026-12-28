# Miniature camera lens, 5 elements, 7.2 mm, f/1.49

- lens: US12306465B2/embodiment-1
- source: US12306465B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.2
- f_number: 1.49
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
head-mounted device". It has 5 elements and 10 aspheric surfaces. The focal length is 7.2 mm at
f/1.49, with a half field of 22.5 degrees.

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
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop |
| 2 | 5.0735 | 1.182 | 1.544 / 56 | element 1, asphere |
| 3 | 15.0961 | 1.675 | air | asphere |
| 4 | -4.094 | 2.2 | 1.686 / 18.4 | element 2, asphere |
| 5 | -9.0412 | 0.495 | air | asphere |
| 6 | 4.0896 | 2.9 | 1.744 / 44.8 | element 3, asphere |
| 7 | -14.7341 | 0.08 | air | asphere |
| 8 | -8.8752 | 2.14 | 1.744 / 44.8 | element 4, asphere |
| 9 | -3.8569 | 0.294 | air | asphere |
| 10 | -3.3891 | 0.5 | 1.669 / 19.5 | element 5, asphere |
| 11 | 10.1976 | 0.75 | air | asphere |
| 12 | infinity | 1.553 | 1.517 / 64.2 |  |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 1.36233 | -5.22944E-04 | 3.35889E-05 | -8.61267E-06 | -5.80182E-07 | 0 |
| 3 | 3.30213 | 2.17221E-03 | 5.19009E-05 | -1.1139E-06 | -1.64723E-06 | 0 |
| 4 | 0.737851 | 1.11821E-02 | -7.64336E-04 | 5.5924E-05 | -1.10579E-06 | 0 |
| 5 | -9.5829 | 3.61571E-04 | -1.43893E-04 | 4.37979E-06 | -3.06043E-08 | 0 |
| 6 | -0.63602 | -2.52127E-03 | 6.43877E-05 | -7.1284E-06 | -5.42391E-08 | 0 |
| 7 | 3.74816 | 1.38451E-04 | -2.86022E-05 | -9.63938E-07 | -2.70136E-08 | 0 |
| 8 | -14.755 | 1.3083E-03 | 6.18647E-05 | -2.64509E-06 | -2.30979E-08 | 0 |
| 9 | -8.85363 | 2.51155E-03 | -4.67159E-05 | -2.56676E-06 | 1.14017E-07 | 0 |
| 10 | -8.57687 | -3.30949E-03 | 4.36369E-04 | -4.04854E-07 | -1.30023E-06 | 5.64343E-08 |
| 11 | 2.53039 | -1.52152E-03 | 6.04991E-04 | 1.23911E-05 | -6.79964E-08 | -6.8E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.49 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.31 | mm | 0.106 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.76 | mm | 0.0621 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.75 | mm | 0.03 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
