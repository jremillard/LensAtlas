# Miniature camera lens, 7 elements, 4.54 mm, f/1.71

- lens: US10935760B2/embodiment-1
- source: US10935760B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: 1.71
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.54 mm at f/1.71, with a half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.469 | air | stop |
| 2 | 1.944 | 0.718 | 1.545 / 56.1 | element 1, asphere |
| 3 | -1118.017 | 0.097 | air | asphere |
| 4 | -8.385 | 0.3 | 1.669 / 19.5 | element 2, asphere |
| 5 | -36.333 | 0.034 | air | asphere |
| 6 | 31.755 | 0.26 | 1.634 / 23.8 | element 3, asphere |
| 7 | 7.059 | 0.128 | air | asphere |
| 8 | infinity | 0.21 | air |  |
| 9 | 8.673 | 0.221 | 1.614 / 26 | element 4, asphere |
| 10 | 7.337 | 0.174 | air | asphere |
| 11 | 3.883 | 0.26 | 1.669 / 19.5 | element 5, asphere |
| 12 | 3.181 | 0.43 | air | asphere |
| 13 | 4.887 | 0.911 | 1.544 / 56 | element 6, asphere |
| 14 | -3.763 | 0.7 | air | asphere |
| 15 | -87.461 | 0.332 | 1.534 / 55.9 | element 7, asphere |
| 16 | 1.627 | 0.4 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.51302 | 1.0877E-02 | -1.2365E-02 | 1.8898E-02 | -1.4245E-02 | 4.9625E-03 | -1.1026E-03 | 0 |
| 3 | -0.000000013693 | 8.52E-03 | 8.787E-05 | -7.7263E-03 | 3.9025E-03 | -8.6779E-04 | 0 | 0 |
| 4 | 11.266 | 4.7629E-02 | -3.1256E-02 | 3.5631E-02 | -3.314E-02 | 1.9085E-02 | -3.9596E-03 | 0 |
| 5 | 90 | 3.973E-02 | -4.6802E-02 | 1.4412E-02 | 7.4957E-03 | 0 | 0 | 0 |
| 6 | 2.8957 | 1.9306E-02 | -4.4596E-02 | 1.5527E-02 | 8.4175E-03 | 0 | 0 | 0 |
| 7 | -78.601 | 3.9542E-02 | -1.1649E-02 | -5.1735E-03 | -1.1303E-02 | 2.5652E-02 | -1.2963E-02 | 0 |
| 9 | 30.798 | -9.6061E-02 | 1.992E-01 | -5.2004E-01 | 5.9934E-01 | -3.8278E-01 | 9.678E-02 | 0 |
| 10 | 17.941 | -2.1138E-01 | 4.2265E-01 | -7.2693E-01 | 6.6895E-01 | -3.4866E-01 | 7.8807E-02 | 0 |
| 11 | -86.556 | -2.0554E-01 | 1.7584E-01 | -7.3632E-02 | -1.3209E-02 | 2.3591E-02 | -6.0632E-03 | 0 |
| 12 | -43.108 | -1.5538E-01 | 1.1143E-01 | -5.3636E-02 | 2.4362E-02 | -8.768E-03 | 1.7743E-03 | -1.4811E-04 |
| 13 | -1.6222 | -2.3849E-02 | -8.3401E-03 | 1.1212E-02 | -5.03E-03 | 9.972E-04 | -8.0668E-05 | -6.7118E-07 |
| 14 | -34.556 | -2.4245E-02 | 2.277E-02 | -1.6756E-02 | 1.0231E-02 | -3.9473E-03 | 8.9683E-04 | -1.1825E-04 |
| 15 | 90 | -2.2988E-01 | 1.3257E-01 | -5.1445E-02 | 1.4831E-02 | -2.9495E-03 | 3.7903E-04 | -2.9746E-05 |
| 16 | -8.3694 | -1.0598E-01 | 6.0031E-02 | -2.4221E-02 | 6.8406E-03 | -1.3192E-03 | 1.6633E-04 | -1.295E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 4.7604E-07 | -1.9966E-08 |
| 14 | 8.4058E-06 | -2.4924E-07 |
| 15 | 1.2934E-06 | -2.3878E-08 |
| 16 | 5.6071E-07 | -1.0277E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.37 | mm | 0.131 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.37 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -82.83 | mm | 0.663 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -30.88 | mm | 0.247 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.06 | mm | 0.0325 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.99 | mm | 0.0239 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
