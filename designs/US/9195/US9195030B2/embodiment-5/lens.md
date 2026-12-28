# Miniature camera lens, 6 elements, 4.03 mm, f/2

- lens: US9195030B2/embodiment-5
- source: US9195030B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
4.03 mm at f/2, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.349 | air | stop |
| 2 | 1.621 | 0.414 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.99 | 0.228 | air | asphere |
| 4 | 1.946 | 0.372 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.309 | 0.102 | air | asphere |
| 6 | 12.664 | 0.377 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.774 | 0.158 | air | asphere |
| 8 | -1.353 | 0.763 | 1.632 / 23.4 | element 4, asphere |
| 9 | -3.957 | 0.101 | air | asphere |
| 10 | 2.152 | 0.578 | 1.535 / 55.7 | element 5, asphere |
| 11 | 7.396 | 0.656 | air | asphere |
| 12 | 6.698 | 0.53 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.708 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.9146 | -3.8249E-02 | -5.6473E-02 | 3.0402E-01 | -6.6615E-01 | 6.3424E-01 | -2.3915E-01 | 0 |
| 3 | 1.5819 | -1.1023E-01 | 4.0095E-02 | 3.3693E-02 | -2.2733E-01 | 2.6822E-01 | -1.5808E-01 | 0 |
| 4 | -7.8084 | -2.6829E-02 | -5.6599E-02 | -1.7077E-01 | 3.6972E-01 | -5.24E-01 | 2.1499E-01 | 0 |
| 5 | -17.591 | -7.8868E-02 | -3.253E-01 | 3.5502E-01 | -6.0426E-01 | 6.8518E-01 | -2.4923E-01 | 0 |
| 6 | -50 | -9.6449E-02 | -1.31E-01 | -2.7277E-01 | 5.0243E-01 | -6.9588E-02 | -9.2193E-02 | 0 |
| 7 | -3.5493 | -5.4217E-02 | -1.1104E-01 | -1.3593E-02 | 3.5445E-01 | -3.8754E-01 | 1.3716E-01 | 0 |
| 8 | -0.63233 | 8.8445E-02 | -1.9183E-01 | 4.008E-01 | -3.9576E-01 | 2.2467E-01 | -5.2511E-02 | 0 |
| 9 | 2.2743 | -1.0749E-01 | 1.9455E-01 | -1.6576E-01 | 1.1017E-01 | -3.9367E-02 | 5.3425E-03 | 0 |
| 10 | -15.695 | 3.3079E-03 | -3.0099E-02 | 1.9885E-02 | -6.4615E-03 | 5.6136E-04 | 1.5143E-04 | -3.3605E-05 |
| 11 | -5.7995 | 3.235E-02 | -4.6618E-02 | 2.6195E-02 | -8.2183E-03 | 1.4052E-03 | -1.1899E-04 | 3.6641E-06 |
| 12 | -14.373 | -2.0307E-01 | 1.2727E-01 | -5.7878E-02 | 1.7098E-02 | -2.9112E-03 | 2.6065E-04 | -9.6125E-06 |
| 13 | -7.1181 | -1.0076E-01 | 5.6468E-02 | -2.2205E-02 | 5.5451E-03 | -8.6033E-04 | 7.407E-05 | -2.6572E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.52 | mm | 0.0922 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.92 | mm | 0.0634 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.22 | mm | 0.0338 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.46 | mm | 0.0437 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
