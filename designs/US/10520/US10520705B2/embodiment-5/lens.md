# Miniature camera lens, 6 elements, 4.54 mm, f/1.78

- lens: US10520705B2/embodiment-5
- source: US10520705B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: 1.78
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.54 mm at f/1.78, with a half field of 41.8 degrees.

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
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.58 | air | stop |
| 2 | 1.636 | 0.798 | 1.535 / 56.3 | element 1, asphere |
| 3 | 7.82 | 0.079 | air | asphere |
| 4 | 47.814 | 0.215 | 1.656 / 21.3 | element 2, asphere |
| 5 | 5.29 | 0.268 | air | asphere |
| 6 | infinity | 0.1 | air |  |
| 7 | 7.468 | 0.279 | 1.607 / 26.6 | element 3, asphere |
| 8 | 5.516 | 0.17 | air | asphere |
| 9 | 16.074 | 0.287 | 1.584 / 28.2 | element 4, asphere |
| 10 | 22.108 | 0.39 | air | asphere |
| 11 | 6 | 0.709 | 1.534 / 55.9 | element 5, asphere |
| 12 | -3.63 | 0.502 | air | asphere |
| 13 | 18.638 | 0.372 | 1.534 / 55.9 | element 6, asphere |
| 14 | 1.507 | 0.4 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.437 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2502 | 1.03E-02 | -1.2126E-02 | 4.5479E-02 | -5.8717E-02 | 3.8579E-02 | -1.0573E-02 | 0 |
| 3 | 0 | -7.6834E-02 | 1.0288E-01 | -7.5484E-02 | 2.5658E-02 | -4.0267E-03 | 0 | 0 |
| 4 | -90 | -9.1279E-02 | 2.3156E-01 | -2.2088E-01 | 1.2292E-01 | -3.733E-02 | 7.7739E-03 | 0 |
| 5 | 10.348 | -6.5902E-02 | 3.8622E-01 | -8.2699E-01 | 1.1755E+00 | -9.0337E-01 | 2.9732E-01 | 0 |
| 7 | 40.191 | -1.4666E-01 | 1.5987E-01 | -4.0606E-01 | 5.1347E-01 | -3.7576E-01 | 1.1588E-01 | 0 |
| 8 | 9.8028 | -1.5007E-01 | 9.8558E-02 | -1.0049E-01 | 4.0813E-02 | -2.5648E-02 | 1.2645E-02 | 0 |
| 9 | 54.942 | -1.2843E-01 | -8.8742E-02 | 3.7711E-01 | -4.0443E-01 | 1.9242E-01 | -3.5763E-02 | 0 |
| 10 | -43.592 | -1.3195E-01 | -4.2173E-03 | 7.6027E-02 | -2.3258E-02 | -8.7382E-03 | 5.1552E-03 | -6.6783E-04 |
| 11 | 0.2208 | 1.7865E-02 | -8.284E-02 | 6.3968E-02 | -2.9323E-02 | 7.9033E-03 | -1.198E-03 | 9.3451E-05 |
| 12 | -24.841 | 5.2746E-02 | -5.963E-02 | 3.2276E-02 | -8.4864E-03 | 3.2128E-04 | 3.9709E-04 | -1.0588E-04 |
| 13 | 5.6277 | -2.3303E-01 | 1.0761E-01 | -2.6789E-02 | 4.9242E-03 | -8.4189E-04 | 1.2475E-04 | -1.2586E-05 |
| 14 | -6.8436 | -1.3799E-01 | 7.1182E-02 | -2.5914E-02 | 6.7396E-03 | -1.2417E-03 | 1.5423E-04 | -1.2075E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -2.7564E-06 | -1.7344E-08 |
| 12 | 1.13E-05 | -4.5256E-07 |
| 13 | 7.1129E-07 | -1.6816E-08 |
| 14 | 5.3492E-07 | -1.0211E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.08 | mm | 0.0726 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -36.73 | mm | 0.294 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 99.07 | mm | 0.793 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.09 | mm | 0.0247 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
