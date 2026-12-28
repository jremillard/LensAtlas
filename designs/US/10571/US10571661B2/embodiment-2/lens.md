# Miniature camera lens, 8 elements, 3.86 mm, f/1.47

- lens: US10571661B2/embodiment-2
- source: US10571661B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 1.47
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 3.86 mm at f/1.47, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.358 | air | stop |
| 2 | 1.873 | 0.521 | 1.545 / 56 | element 1, asphere |
| 3 | 3.234 | 0.082 | air | asphere |
| 4 | 2.316 | 0.202 | 1.671 / 19.5 | element 2, asphere |
| 5 | 1.758 | 0.16 | air | asphere |
| 6 | 2.045 | 0.503 | 1.544 / 56 | element 3, asphere |
| 7 | 6.865 | 0.048 | air | asphere |
| 8 | infinity | 0.339 | air |  |
| 9 | -32.701 | 0.26 | 1.671 / 19.5 | element 4, asphere |
| 10 | 9.863 | 0.085 | air | asphere |
| 11 | -4.301 | 0.484 | 1.544 / 56 | element 5, asphere |
| 12 | -1.76 | 0.075 | air | asphere |
| 13 | 112.292 | 0.364 | 1.671 / 19.5 | element 6, asphere |
| 14 | -22.222 | 0.423 | air | asphere |
| 15 | 1.902 | 0.34 | 1.544 / 56 | element 7, asphere |
| 16 | 1.113 | 0.359 | air | asphere |
| 17 | -6.996 | 0.35 | 1.544 / 56 | element 8, asphere |
| 18 | -93.135 | 0.25 | air | asphere |
| 19 | infinity | 0.1 | 1.517 / 64.2 |  |
| 20 | infinity | 0.108 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.13524 | -1.3031E-04 | 1.5256E-03 | -2.9479E-02 | 3.1224E-02 | -2.1644E-02 | 4.6368E-03 | 0 |
| 3 | 0.53969 | -4.2969E-02 | -7.5619E-02 | 7.5476E-02 | -3.4856E-02 | 5.3303E-03 | 0 | 0 |
| 4 | -19.953 | 2.0893E-02 | -1.8379E-01 | 3.0327E-01 | -2.1831E-01 | 8.8695E-02 | -1.598E-02 | 0 |
| 5 | -9.9928 | -1.7829E-03 | -7.7109E-02 | 1.8403E-01 | -1.2731E-01 | 3.6808E-02 | -1.0098E-04 | 0 |
| 6 | -9.4801 | 4.9091E-02 | -1.0889E-01 | 1.1772E-01 | -8.7029E-02 | 2.0446E-02 | 5.4879E-03 | -6.3288E-14 |
| 7 | 9.317 | -2.7703E-02 | -2.4663E-02 | -7.6394E-03 | -1.2633E-02 | 9.7559E-03 | -9.8383E-04 | 0 |
| 9 | 90 | -2.0881E-01 | 9.025E-02 | -2.329E-01 | 3.0447E-01 | -1.4061E-01 | -6.9724E-03 | 1.5001E-02 |
| 10 | 51.627 | -3.3392E-01 | 9.3714E-01 | -2.0276E+00 | 2.2804E+00 | -1.3713E+00 | 4.1305E-01 | -4.8314E-02 |
| 11 | 9.3342 | -2.0264E-01 | 1.3512E+00 | -2.9796E+00 | 3.4675E+00 | -2.3369E+00 | 9.1943E-01 | -2.0171E-01 |
| 12 | -0.96236 | 1.581E-01 | -3.6216E-01 | 4.6587E-01 | -3.3558E-01 | 1.3221E-01 | -2.4771E-02 | 1.4573E-03 |
| 13 | 6 | 2.3064E-01 | -6.1552E-01 | 7.3141E-01 | -5.9386E-01 | 3.2191E-01 | -1.1329E-01 | 2.3359E-02 |
| 14 | -90 | 9.598E-02 | -2.004E-01 | 1.481E-01 | -7.038E-02 | 2.0538E-02 | -3.1945E-03 | 2.0064E-04 |
| 15 | -7.2554 | -2.7196E-01 | 1.5314E-01 | -7.0242E-02 | 2.163E-02 | -1.5091E-03 | -1.2865E-03 | 4.3817E-04 |
| 16 | -3.7601 | -2.1167E-01 | 1.5311E-01 | -8.9515E-02 | 3.6277E-02 | -9.46E-03 | 1.5354E-03 | -1.4866E-04 |
| 17 | -67.96 | -5.3883E-02 | 7.3396E-02 | -5.9767E-02 | 2.8548E-02 | -8.3072E-03 | 1.4891E-03 | -1.6026E-04 |
| 18 | 90 | -5.4065E-02 | 6.1904E-02 | -3.4069E-02 | 1.1055E-02 | -2.3126E-03 | 3.1694E-04 | -2.75E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 9.8183E-06 | 0 |
| 11 | 2.0189E-02 | 0 |
| 12 | 0 | 0 |
| 13 | -2.094E-03 | 0 |
| 14 | 0 | 0 |
| 15 | -5.6988E-05 | 2.7666E-06 |
| 16 | 7.7983E-06 | -1.6911E-07 |
| 17 | 9.494E-06 | -2.38E-07 |
| 18 | 1.3682E-06 | -2.967E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.2 | mm | 0.0576 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.72 | mm | 0.102 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.16 | mm | 0.0413 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.27 | mm | 0.0902 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.13 | mm | 0.041 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 27.69 | mm | 0.222 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.82 | mm | 0.0466 | printed | TABLE-US-00005 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -13.92 | mm | 0.111 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
