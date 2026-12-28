# Miniature camera lens, 5 elements, 3.656 mm, f/2

- lens: US9671592B2/embodiment-5
- source: US9671592B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.656
- f_number: 2
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.656 mm at
f/2, with a half field of 44 degrees.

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
- Half field: 43.9999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.052122 | air | stop |
| 2 | 2.39061 | 0.492271 | 1.565 / 58 | element 1, asphere |
| 3 | 16.54195 | 0.536884 | air | asphere |
| 4 | -1.23181 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.41062 | 0.05 | air | asphere |
| 6 | 2.79647 | 0.37882 | 1.565 / 58 | element 3, asphere |
| 7 | 3.26865 | 0.460508 | air | asphere |
| 8 | -13.2436 | 1.434117 | 1.565 / 58 | element 4, asphere |
| 9 | -1.07762 | 0.305261 | air | asphere |
| 10 | -8.49993 | 0.390362 | 1.607 / 26.6 | element 5, asphere |
| 11 | 1.19641 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.351778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.583201 | -1.39801E-02 | -1.14615E-02 | -3.3876E-02 | 2.23099E-02 | -1.97662E-02 | 9.94471E-08 |
| 3 | -26.173912 | -5.06812E-02 | -1.96663E-02 | -5.21056E-02 | 3.6144E-02 | 5.18266E-04 | -8.78468E-03 |
| 4 | -4.811302 | -3.54808E-02 | 7.99036E-02 | 1.10669E-02 | -1.31313E-02 | 1.32373E-03 | -2.68848E-04 |
| 5 | -4.647588 | 1.70111E-02 | 7.80843E-02 | 3.06095E-02 | -3.45576E-02 | 7.40105E-03 | -6.71696E-04 |
| 6 | -28.439305 | -2.1677E-02 | -4.72731E-03 | 9.38473E-03 | -1.83976E-02 | 1.13057E-02 | -3.03176E-03 |
| 7 | -29.502437 | -4.65193E-02 | 1.39892E-02 | -8.27555E-03 | -2.74299E-03 | 2.70788E-03 | -7.12757E-04 |
| 8 | 39.915628 | 5.06752E-03 | -1.93075E-03 | -2.38368E-03 | 6.23443E-04 | 2.5623E-04 | -5.29139E-05 |
| 9 | -3.851992 | -2.36191E-02 | -7.13313E-04 | -4.65846E-05 | 6.54081E-05 | 4.05326E-05 | 1.03003E-07 |
| 10 | 3.562181 | -8.21991E-03 | -2.77996E-02 | 5.88347E-03 | 2.70564E-04 | -1.53684E-04 | -1.60746E-06 |
| 11 | -6.830542 | -2.57611E-02 | 2.0741E-03 | -1.45727E-04 | -1.93065E-06 | 7.31541E-07 | -4.23013E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65623 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.86914 | mm | 0.039 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -26.611 | mm | 0.213 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.4721 | mm | 0.212 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.98507 | mm | 0.0159 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.69039 | mm | 0.0135 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
