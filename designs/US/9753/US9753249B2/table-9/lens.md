# Camera lens, 6 elements, 8.21 mm, f/1.65

- lens: US9753249B2/table-9
- source: US9753249B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.21
- f_number: 1.65
- half_field_deg: 20.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image capturing
unit and electronic device". It has 6 elements and 6 aspheric surfaces. The focal length is 8.21 mm
at f/1.65, with a half field of 20.3 degrees.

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
- Half field: 20.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.9 | 2.58 | 1.603 / 38 | element 1 |
| 2 | 4.461 | 0.552 | air |  |
| 3 | 6.795 | 2.231 | 1.804 / 46.6 | element 2 |
| 4 | 12.428 | 0.611 | air |  |
| 5 | infinity | -0.461 | air | stop |
| 6 | 5.08 | 0.82 | 1.804 / 46.6 | element 3, asphere |
| 7 | 4.991 | 1.175 | air | asphere |
| 8 | -4.656 | 2.6 | 1.741 / 52.6 | element 4 |
| 9 | -4.991 | 0.1 | air |  |
| 10 | 7.255 | 3.278 | 1.804 / 46.6 | element 5, asphere |
| 11 | -6.801 | 0.253 | air | asphere |
| 12 | -4.309 | 3.8 | 1.66 / 20.4 | element 6, asphere |
| 13 | -35.466 | 1 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 1.465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | -0.46982 | 8.6744E-04 | 1.5344E-04 |
| 7 | 0.49412 | -2.0451E-04 | 2.2357E-04 |
| 10 | -1.1841 | -2.3287E-05 | -1.2097E-05 |
| 11 | -2.7054 | 2.4485E-04 | -1.9518E-05 |
| 12 | -3.0583 | 1.4356E-03 | -4.0032E-05 |
| 13 | 1.7345 | 3.5885E-03 | -4.1211E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.21 | mm | 0.0328 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.98 | mm | 0.152 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.85 | mm | 0.127 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 113.83 | mm | 0.911 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 40.66 | mm | 0.325 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.87 | mm | 0.039 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.81 | mm | 0.0625 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
