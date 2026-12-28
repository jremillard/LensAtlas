# Miniature camera lens, 7 elements, 7.952 mm, f/1.6

- lens: US9874725B2/embodiment-6
- source: US9874725B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.952
- f_number: 1.6
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 7.952 mm at
f/1.6, with a half field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.15378017 | 0.46 | 1.565 / 58 | element 1, asphere |
| 2 | -6.091922268 | 0.696 | air | asphere |
| 3 | infinity | -0.646 | air | stop |
| 4 | 4.85331991 | 0.618 | 1.565 / 58 | element 2, asphere |
| 5 | 6.422358142 | 1.537 | air | asphere |
| 6 | -8.637723324 | 0.228 | 1.661 / 20.4 | element 3, asphere |
| 7 | -11.96251285 | 0.05 | air | asphere |
| 8 | 22.93449667 | 1.683 | 1.565 / 58 | element 4, asphere |
| 9 | 41.47044564 | 0.916 | air | asphere |
| 10 | -12.74945819 | 0.509 | 1.565 / 58 | element 5, asphere |
| 11 | -4.832327846 | 0.05 | air | asphere |
| 12 | 27.5195136 | 1.799 | 1.565 / 58 | element 6, asphere |
| 13 | -7.255521939 | 1.371 | air | asphere |
| 14 | -4.356697444 | 0.945 | 1.55 / 56.5 | element 7, asphere |
| 15 | 9.335709103 | 0.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.841 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.678348 | 2.039771E-03 | 5.626988E-05 | 1.331501E-06 | 2.864577E-07 |
| 2 | -18.77086 | -9.611379E-04 | 2.952978E-04 | -1.797974E-05 | 1.039124E-06 |
| 4 | 0.1093902 | -1.757248E-03 | 1.94715E-04 | -2.012071E-05 | 1.736851E-06 |
| 5 | -26.07686 | -7.062438E-04 | -1.361494E-04 | 9.77706E-06 | -8.849694E-07 |
| 6 | -4.974165 | -2.939785E-03 | -3.176921E-04 | 7.205189E-06 | -3.753394E-06 |
| 7 | -50 | 6.312656E-04 | 2.13693E-04 | -6.167955E-05 | 2.77674E-06 |
| 8 | -50 | 2.382208E-03 | -3.018008E-05 | 4.249217E-07 | 5.531796E-08 |
| 9 | 50 | -4.061244E-03 | -3.501397E-05 | -8.151228E-06 | 6.774486E-07 |
| 10 | -7.644132 | 1.715322E-03 | -2.728071E-04 | -1.222845E-05 | 3.553203E-07 |
| 11 | -1.647013 | 2.332511E-03 | -4.061218E-05 | -1.195045E-05 | 1.299701E-06 |
| 12 | 36.0839 | -1.437148E-03 | -6.881864E-05 | 2.561658E-06 | -3.340028E-07 |
| 13 | -0.7412981 | -5.602721E-04 | -5.071668E-05 | -3.247016E-06 | 3.426015E-08 |
| 14 | -0.3249252 | -1.438665E-03 | 2.829296E-05 | 2.993982E-06 | 7.2464E-08 |
| 15 | -21.78105 | -1.43634E-03 | 2.04689E-05 | 1.10332E-07 | -6.774976E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.9521 | mm | 0.0318 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 22.93 | mm | 0.183 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 30.676 | mm | 0.245 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -47.92 | mm | 0.383 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 87.653 | mm | 0.701 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.418 | mm | 0.107 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.324 | mm | 0.0826 | printed | TABLE-US-00024 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.254 | mm | 0.042 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -48.3362): patent's element focal length is at the 555
  nm reference; the printed index 1.661 is the d-line value (~0.8% off).
