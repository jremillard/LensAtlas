# Wide-angle lens, 6 elements, 0.619 mm, f/1.4

- lens: US9880396B2/embodiment-2
- source: US9880396B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.619
- f_number: 1.4
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 6 elements and 11 aspheric surfaces. The focal length is 0.619 mm at
f/1.4, with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.8774 | 7.063618 | 1.565 / 58 | element 1, asphere |
| 2 | 15.35861 | 33.9904 | air | asphere |
| 3 | -16.2725 | 9.930898 | 1.565 / 58 | element 2, conic |
| 4 | 4.97024 | 8.893199 | air | asphere |
| 5 | 7.8305 | 3.58333 | 1.632 / 23.4 | element 3, asphere |
| 6 | 155.7821 | 6.217745 | air | asphere |
| 7 | infinity | 1.040634 | air | stop |
| 8 | 7.67417 | 2.376676 | 1.565 / 58 | element 4, asphere |
| 9 | -2.38325 | 0.112276 | air | asphere |
| 10 | -2.94708 | 0.594798 | 1.632 / 23.4 | element 5, asphere |
| 11 | 9.02522 | 0.961632 | air | asphere |
| 12 | 6.8787 | 5.587103 | 1.565 / 54.5 | element 6, asphere |
| 13 | -1.04562 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.018668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -18.7187 | -1.85104E-05 | -4.04688E-09 | 1.39611E-11 | -2.28472E-14 |
| 2 | -0.757501 | -1.66718E-06 | 1.44638E-08 | 2.32209E-11 | -9.81843E-14 |
| 3 | -49.97502 | 0 | 0 | 0 | 0 |
| 4 | -0.697235 | -4.94812E-04 | -6.42619E-06 | 1.34922E-07 | -1.85047E-09 |
| 5 | 0.497587 | -5.64379E-05 | -8.56689E-06 | 1.45026E-07 | 1.95391E-09 |
| 6 | -46.612966 | 4.10019E-04 | 4.35034E-06 | 1.04281E-07 | 1.60744E-08 |
| 8 | -32.610158 | 8.60989E-03 | -1.86833E-03 | 2.07143E-04 | -2.51947E-05 |
| 9 | -2.812885 | 1.1363E-03 | 7.37866E-04 | -4.55259E-05 | 4.28022E-06 |
| 10 | -1.662291 | -4.316E-04 | 3.10523E-04 | -2.83382E-05 | 5.27478E-06 |
| 11 | -50 | -1.26448E-03 | 2.80403E-04 | 6.16877E-05 | -5.66085E-06 |
| 12 | -0.466737 | -1.47496E-04 | 1.95982E-06 | 3.21148E-06 | -1.33963E-07 |
| 13 | -3.324712 | 2.68338E-03 | -1.2222E-06 | 1.89617E-06 | -1.79609E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.619 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -30.9826 | mm | 0.248 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.74579 | mm | 0.046 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.8256 | mm | 0.103 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.5084 | mm | 0.0281 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.42232 | mm | 0.0274 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.14937 | mm | 0.0172 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
