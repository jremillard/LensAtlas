# Miniature camera lens, 6 elements, 4.63 mm, f/2.45

- lens: US10175456B2/embodiment-2
- source: US10175456B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 2.45
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.63 mm at f/2.45, with a half field of 28.9 degrees.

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
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.309 | air | stop |
| 2 | 1.514 | 0.885 | 1.545 / 56.1 | element 1, asphere |
| 3 | -15.408 | 0.078 | air | asphere |
| 4 | -4.597 | 0.21 | 1.66 / 20.4 | element 2, asphere |
| 5 | -35.585 | 0.106 | air | asphere |
| 6 | 2.999 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 1.752 | 0.61 | air | asphere |
| 8 | 6.948 | 0.299 | 1.66 / 20.4 | element 4, asphere |
| 9 | 8.389 | 0.315 | air | asphere |
| 10 | -19.488 | 0.624 | 1.545 / 56.1 | element 5, asphere |
| 11 | 3.488 | 0.05 | air | asphere |
| 12 | 1.867 | 0.7 | 1.584 / 28.2 | element 6, asphere |
| 13 | 2.537 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.97084 | 2.7857E-02 | 1.0022E-02 | -2.3325E-02 | 2.424E-02 | -1.724E-02 | 0 | 0 |
| 3 | 90 | 7.7381E-02 | -1.9465E-01 | 2.4808E-01 | -2.1212E-01 | 6.7517E-02 | 0 | 0 |
| 4 | 2.4035 | 2.7629E-01 | -4.1026E-01 | 6.8557E-01 | -5.7092E-01 | 1.8481E-01 | 0 | 0 |
| 5 | 90 | 1.8787E-01 | -1.2745E-01 | 3.967E-01 | -2.4125E-01 | 1.0748E-01 | 0 | 0 |
| 6 | -28.279 | -6.515E-02 | 1.0187E-01 | -3.6501E-02 | 8.5724E-02 | -5.1267E-02 | 0 | 0 |
| 7 | -4.9938 | -4.8168E-02 | 1.8532E-01 | -2.0442E-01 | 1.8812E-01 | -8.4147E-02 | 0 | 0 |
| 8 | 23.921 | -7.8513E-02 | 1.7737E-03 | 2.4494E-02 | -3.7956E-02 | 1.9013E-02 | -3.7666E-03 | 0 |
| 9 | 29.845 | -7.1464E-02 | -4.9766E-02 | 9.1127E-02 | -7.3889E-02 | 2.9946E-02 | -4.6073E-03 | 0 |
| 10 | -90 | 3.9031E-02 | -1.9541E-01 | 1.7506E-01 | -9.9087E-02 | 3.2607E-02 | -4.2406E-03 | 0 |
| 11 | 2.1188 | -1.112E-01 | 1.0735E-02 | 1.9644E-02 | -1.7957E-02 | 5.1302E-03 | -5.1213E-04 | 0 |
| 12 | -8.0998 | -1.0866E-01 | 1.0862E-02 | 3.8472E-02 | -2.9058E-02 | 8.555E-03 | -1.1358E-03 | 5.678E-05 |
| 13 | -0.16175 | -1.3182E-01 | 3.0986E-02 | -2.1782E-03 | -1.6731E-03 | 5.4723E-04 | -7.2539E-05 | 3.8321E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.02 | mm | 0.0642 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.21 | mm | 0.0577 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 56.63 | mm | 0.453 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.38 | mm | 0.043 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.73 | mm | 0.0698 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
