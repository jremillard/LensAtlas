# Miniature camera lens, 8 elements, 5.72 mm, f/1.5

- lens: US11314050B2/embodiment-10
- source: US11314050B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.72
- f_number: 1.5
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 5.72 mm at f/1.5, with a half field of 39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.844 | air | stop |
| 2 | 2.445 | 0.386 | 1.545 / 56.1 | element 1, asphere |
| 3 | 2.744 | 0.084 | air | asphere |
| 4 | 2.706 | 0.865 | 1.544 / 56 | element 2, asphere |
| 5 | 13.577 | 0.039 | air | asphere |
| 6 | 14.169 | 0.201 | 1.66 / 20.4 | element 3, asphere |
| 7 | 5.466 | 0.346 | air | asphere |
| 8 | infinity | 0.181 | air |  |
| 9 | 9.97 | 0.346 | 1.679 / 18.4 | element 4, asphere |
| 10 | 5.91 | 0.083 | air | asphere |
| 11 | 15.883 | 0.616 | 1.544 / 56 | element 5, asphere |
| 12 | -25.166 | 0.424 | air | asphere |
| 13 | 60.496 | 0.542 | 1.562 / 44.6 | element 6, asphere |
| 14 | -12.003 | 0.196 | air | asphere |
| 15 | 4.529 | 0.572 | 1.562 / 44.6 | element 7, asphere |
| 16 | -56.116 | 0.44 | air | asphere |
| 17 | -10.012 | 0.501 | 1.544 / 56 | element 8, asphere |
| 18 | 2.678 | 0.5 | air | asphere |
| 19 | infinity | 0.21 | 1.517 / 64.2 |  |
| 20 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.52842 | 1.2124E-02 | -1.8345E-02 | 1.9477E-02 | -1.1387E-02 | 3.7248E-03 | -6.0339E-04 | 3.5261E-05 |
| 3 | -0.18831 | 2.7068E-02 | -5.8215E-02 | 5.812E-02 | -3.5615E-02 | 1.2858E-02 | -2.3953E-03 | 1.7323E-04 |
| 4 | 0.024101 | 2.6756E-02 | -5.298E-02 | 5.4303E-02 | -3.4819E-02 | 1.3195E-02 | -2.64E-03 | 2.1609E-04 |
| 5 | -26.045 | -2.6191E-02 | 3.7484E-02 | -3.7351E-02 | 2.3436E-02 | -8.541E-03 | 1.6491E-03 | -1.2761E-04 |
| 6 | 49.631 | -4.5547E-02 | 7.4578E-02 | -7.7054E-02 | 5.3776E-02 | -2.2423E-02 | 5.0395E-03 | -4.6565E-04 |
| 7 | 7.0418 | -2.6192E-02 | 5.3498E-02 | -6.2683E-02 | 4.9386E-02 | -2.2964E-02 | 5.5782E-03 | -5.2375E-04 |
| 9 | -57.273 | -5.1074E-02 | 5.0927E-02 | -8.4256E-02 | 6.9584E-02 | -3.4194E-02 | 9.0841E-03 | -9.6747E-04 |
| 10 | -40.888 | -6.0479E-02 | 8.2757E-02 | -1.0545E-01 | 7.3822E-02 | -3.0221E-02 | 6.1145E-03 | -1.2414E-05 |
| 11 | -99 | -7.6504E-02 | 9.1098E-02 | -8.6447E-02 | 5.1025E-02 | -1.5929E-02 | 1.0332E-03 | 8.8375E-04 |
| 12 | 15.723 | -3.5651E-02 | -2.5262E-03 | 1.0972E-02 | -1.0443E-02 | 5.7042E-03 | -1.5605E-03 | 1.2444E-04 |
| 13 | 73.041 | -2.1057E-02 | 2.4249E-02 | -3.7517E-02 | 3.1611E-02 | -1.724E-02 | 5.9918E-03 | -1.2592E-03 |
| 14 | -82.931 | -6.0127E-02 | 1.2408E-02 | 8.596E-03 | -9.2482E-03 | 3.7602E-03 | -8.1769E-04 | 1.0037E-04 |
| 15 | 0.07559 | -3.2409E-02 | -3.0029E-02 | 1.8953E-02 | -5.4856E-03 | 7.4636E-04 | -4.0355E-05 | 1.071E-06 |
| 16 | -99 | 6.517E-02 | -7.8366E-02 | 3.4447E-02 | -8.8871E-03 | 1.3955E-03 | -1.2785E-04 | 5.8516E-06 |
| 17 | 1.6318 | -5.0388E-02 | -1.0355E-02 | 9.249E-03 | -2.1967E-03 | 2.833E-04 | -2.2323E-05 | 1.0814E-06 |
| 18 | -0.736 | -9.7127E-02 | 2.7965E-02 | -6.0303E-03 | 9.4704E-04 | -1.0708E-04 | 8.3262E-06 | -4.166E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -1.949E-04 | 2.123E-05 |
| 11 | -2.5501E-04 | 2.1343E-05 |
| 12 | 2.1436E-05 | -3.1508E-06 |
| 13 | 1.4317E-04 | -6.6699E-06 |
| 14 | -6.5787E-06 | 1.7941E-07 |
| 15 | -1.9346E-07 | 1.3564E-08 |
| 16 | -5.3679E-08 | -3.3607E-09 |
| 17 | -2.9797E-08 | 3.5886E-10 |
| 18 | 1.1994E-08 | -1.504E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 28.34 | mm | 0.227 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.04 | mm | 0.0483 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.61 | mm | 0.109 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.13 | mm | 0.177 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.99 | mm | 0.144 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.88 | mm | 0.143 | printed | TABLE-US-00027 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 7.48 | mm | 0.0598 | printed | TABLE-US-00027 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3.83 | mm | 0.0306 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
