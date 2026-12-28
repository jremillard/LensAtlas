# Wide-angle lens, 6 elements, 2.06 mm, f/2.22

- lens: US10175454B2/embodiment-8
- source: US10175454B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.06
- f_number: 2.22
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.06 mm at f/2.22, with a half field of 80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.545 / 56 | element 1, asphere |
| 2 | 4.114 | 4.244 | air | asphere |
| 3 | -6.188 | 2.998 | 1.603 / 28.5 | element 2, asphere |
| 4 | -4.214 | 1.356 | air | asphere |
| 5 | -123.132 | 2.57 | 1.534 / 55.9 | element 3, asphere |
| 6 | -3.05 | 0.036 | air | asphere |
| 7 | infinity | 0.014 | air | stop |
| 8 | 5.953 | 0.463 | 1.66 / 20.4 | element 4, asphere |
| 9 | 2.11 | 0.126 | air | asphere |
| 10 | 3.33 | 1.289 | 1.511 / 56.8 | element 5, asphere |
| 11 | -2.772 | 1.589 | air | asphere |
| 12 | -18.209 | 0.66 | 1.642 / 22.5 | element 6, asphere |
| 13 | 3.41 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.318 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2285E-04 | -8.5357E-07 | 4.0014E-08 | -8.7716E-10 | 9.3818E-12 | -5.327E-14 | 1.3694E-16 |
| 2 | 0.063228 | -3.6603E-04 | -1.3636E-05 | 4.569E-07 | -5.774E-07 | 6.7356E-08 | -3.7706E-09 | 9.1736E-11 |
| 3 | -1.4438 | -8.9834E-05 | -1.0094E-04 | 5.2379E-06 | -4.4783E-08 | -1.2795E-09 | 0 | 0 |
| 4 | -5.303 | -1.8594E-03 | 3.9141E-07 | 5.4887E-06 | -2.9029E-07 | 6.6786E-09 | 0 | 0 |
| 5 | -60.967 | 3.035E-03 | -2.681E-03 | 5.2012E-04 | -5.5085E-05 | 0 | 0 | 0 |
| 6 | -18.976 | -4.1868E-02 | 2.6338E-02 | -1.867E-02 | 8.1293E-03 | -1.6439E-03 | 7.7638E-05 | 0 |
| 8 | -86.504 | -1.0368E-02 | -2.8524E-02 | 1.6609E-02 | -7.8743E-03 | 1.2864E-03 | 0 | 0 |
| 9 | -3.9405 | -7.2989E-02 | 6.7755E-02 | -5.1059E-02 | 2.1444E-02 | -5.5859E-03 | 6.476E-04 | 0 |
| 10 | 2.5846 | -3.5671E-02 | 3.9026E-02 | -2.855E-02 | 1.5253E-02 | -5.9481E-03 | 1.3935E-03 | -1.3724E-04 |
| 11 | -5.9429 | -3.9517E-02 | 1.8505E-02 | -1.1547E-02 | 9.9777E-03 | -4.5391E-03 | 1.3704E-03 | -1.6007E-04 |
| 12 | -41.228 | -1.1534E-01 | 3.7559E-02 | -1.988E-02 | 8.6809E-03 | -2.5098E-03 | 4.1074E-04 | -2.7093E-05 |
| 13 | -17.884 | -5.5881E-02 | 1.7326E-02 | -5.1881E-03 | 1.0428E-03 | -1.3195E-04 | 9.5945E-06 | -2.8593E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.06 | mm | 0.00824 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.55 | mm | 0.0604 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.94 | mm | 0.112 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
