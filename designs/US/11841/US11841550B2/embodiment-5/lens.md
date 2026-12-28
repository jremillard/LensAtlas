# Miniature camera lens, 6 elements, 3.81 mm, f/2.24

- lens: US11841550B2/embodiment-5
- source: US11841550B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.24
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.81 mm at f/2.24, with a half field of 31.8 degrees.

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
- Half field: 31.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.178 | air | stop |
| 2 | -2.195 | 0.768 | 1.669 / 19.5 | element 1, asphere |
| 3 | -2.645 | 0.05 | air | asphere |
| 4 | -9.976 | 0.729 | 1.544 / 56 | element 2, asphere |
| 5 | -2.419 | 0.03 | air | asphere |
| 6 | infinity | 3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.03 | air |  |
| 8 | 67.012 | 0.244 | 1.669 / 19.5 | element 3, asphere |
| 9 | 3.295 | 0.361 | air | asphere |
| 10 | -57.603 | 0.9 | 1.544 / 56 | element 4, asphere |
| 11 | -2.063 | 0.03 | air | asphere |
| 12 | infinity | 0 | air |  |
| 13 | 12.608 | 0.717 | 1.544 / 56 | element 5, asphere |
| 14 | 48.536 | 0.18 | air | asphere |
| 15 | 1.21 | 0.427 | 1.544 / 56 | element 6, asphere |
| 16 | 0.959 | 0.8 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.606 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.8417 | 2.3046E-02 | -3.8123E-02 | 4.1033E-02 | -6.9358E-03 | -1.6581E-02 | 1.0551E-02 |
| 3 | -2.994 | 1.5168E-02 | 9.9309E-03 | -2.9451E-02 | 1.5441E-02 | 3.629E-03 | 7.9155E-04 |
| 4 | -1 | -4.8609E-02 | -4.0187E-02 | 1.0468E-02 | -1.7198E-03 | -8.9735E-03 | 5.8027E-03 |
| 5 | 2.0894 | -2.3181E-02 | 6.8862E-03 | -2.9763E-03 | 9.1458E-04 | -6.6795E-04 | 4.28E-04 |
| 8 | -1 | 8.0466E-03 | 2.6999E-03 | -3.1899E-05 | -1.3774E-04 | -2.2578E-05 | 8.0769E-06 |
| 9 | -0.15607 | 4.0356E-04 | 8.1277E-04 | 5.9546E-05 | -2.8591E-05 | -1.0128E-05 | -7.2104E-07 |
| 10 | -100 | 1.1626E-02 | 1.1193E-03 | 3.9365E-04 | 1.1491E-04 | 7.6877E-06 | -7.0171E-06 |
| 11 | -1.3803 | 6.3216E-03 | 2.3899E-03 | 2.9378E-04 | 1.0774E-04 | 1.8067E-05 | -5.609E-07 |
| 13 | 18.824 | 1.2396E-02 | 9.4988E-04 | -1.0408E-04 | -3.8528E-05 | -1.5371E-06 | 2.3858E-06 |
| 14 | -624.91 | 5.8973E-03 | -2.5667E-03 | 6.9079E-05 | 1.6383E-05 | 1.9176E-06 | 1.1626E-06 |
| 15 | -2.5749 | 2.9643E-02 | -1.9516E-02 | -6.1789E-04 | 2.8858E-04 | 2.1098E-05 | -5.1303E-06 |
| 16 | -2.3811 | 4.632E-02 | -4.0861E-02 | 6.4201E-03 | -2.57E-04 | -8.1077E-07 | -1.1274E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -61.16 | mm | 0.489 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.68 | mm | 0.0454 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.19 | mm | 0.0415 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 31.09 | mm | 0.249 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -21.12 | mm | 0.169 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
