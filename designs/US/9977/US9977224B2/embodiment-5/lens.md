# Miniature camera lens, 6 elements, 5.65 mm, f/1.35

- lens: US9977224B2/embodiment-5
- source: US9977224B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.65
- f_number: 1.35
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.65 mm at f/1.35, with a half field of 23.8 degrees.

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
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.377 | 1.8 | 1.535 / 55.8 | element 1, asphere |
| 2 | 28.626 | 0.177 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 41.858 | 0.224 | 1.671 / 19.5 | element 2, asphere |
| 5 | 4.264 | 0.035 | air | asphere |
| 6 | 2.237 | 0.644 | 1.535 / 55.8 | element 3, asphere |
| 7 | 3.896 | 0.898 | air | asphere |
| 8 | 36.304 | 0.526 | 1.639 / 23.3 | element 4, asphere |
| 9 | -3.001 | 0.062 | air | asphere |
| 10 | -2.049 | 0.511 | 1.583 / 30.2 | element 5, asphere |
| 11 | -8.068 | 0.114 | air | asphere |
| 12 | -4.222 | 1.2 | 1.671 / 19.5 | element 6, asphere |
| 13 | -47.393 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.585 | 1.1716E-02 | -7.1348E-04 | 5.9164E-04 | -2.0114E-04 | 1.7417E-05 | 0 | 0 |
| 2 | -73.74 | 5.6895E-02 | -5.3784E-02 | 2.003E-02 | -3.5383E-03 | 2.5297E-04 | 0 | 0 |
| 4 | 83.184 | 2.281E-01 | -2.2103E-01 | 9.5793E-02 | -1.8658E-02 | 1.3678E-03 | 0 | 0 |
| 5 | -42.379 | 3.1929E-01 | -2.3767E-01 | 2.2638E-02 | 3.9283E-02 | -1.0098E-02 | 0 | 0 |
| 6 | -16.674 | 1.8067E-01 | -6.3121E-02 | -8.3196E-02 | 7.3251E-02 | -1.5041E-02 | 0 | 0 |
| 7 | -29.76 | 1.1653E-02 | 2.097E-02 | -4.4024E-02 | 2.7872E-02 | -6.4336E-03 | 0 | 0 |
| 8 | 90 | -9.5138E-02 | 6.9922E-02 | -1.7684E-01 | 1.5184E-01 | -8.3536E-02 | 2.0125E-02 | 0 |
| 9 | -34.846 | -2.8633E-01 | 3.0931E-01 | -3.3203E-01 | 2.5185E-01 | -1.1356E-01 | 2.1278E-02 | 0 |
| 10 | -2.6705 | -1.5988E-01 | 2.2633E-01 | -2.2692E-01 | 1.7295E-01 | -7.7909E-02 | 1.3664E-02 | 0 |
| 11 | -90 | -4.9285E-03 | 4.5999E-04 | 4.2778E-03 | -6.3621E-03 | 2.1422E-03 | -2.3631E-04 | 0 |
| 12 | -51.597 | -3.6395E-02 | -2.0507E-02 | 4.9511E-02 | -3.4252E-02 | 1.169E-02 | -1.9838E-03 | 1.3266E-04 |
| 13 | -90 | 2.3917E-02 | -3.431E-02 | 1.7811E-02 | -5.5074E-03 | 1.011E-03 | -9.9728E-05 | 4.0119E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.65 | mm | 0.0226 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.73 | mm | 0.0378 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.09 | mm | 0.0567 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.65 | mm | 0.0692 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.36 | mm | 0.0349 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.99 | mm | 0.0559 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
