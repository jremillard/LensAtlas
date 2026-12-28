# Wide-angle lens, 6 elements, 2.88 mm, f/2.03

- lens: US10656386B2/embodiment-2
- source: US10656386B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.03
- half_field_deg: 48.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.88 mm at f/2.03, with a half field of 48.5 degrees.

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
- Half field: 48.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.018 | air | stop |
| 2 | 3.748 | 0.292 | 1.559 / 40.4 | element 1, asphere |
| 3 | infinity | 0.084 | air | asphere |
| 4 | -5.742 | 0.548 | 1.544 / 56 | element 2, asphere |
| 5 | -1.436 | -0.118 | air | asphere |
| 6 | infinity | 0.148 | air |  |
| 7 | 2.294 | 0.24 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.436 | 0.493 | air | asphere |
| 9 | -1.112 | 0.281 | 1.634 / 23.8 | element 4, asphere |
| 10 | -2.616 | 0.03 | air | asphere |
| 11 | 5.26 | 0.763 | 1.559 / 40.4 | element 5, asphere |
| 12 | -0.68 | 0.03 | air | asphere |
| 13 | -100 | 0.44 | 1.559 / 40.4 | element 6, asphere |
| 14 | 0.739 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.474 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 19.906 | -2.0017E-01 | -2.3112E-01 | 7.3478E-02 | -4.8673E-01 | 6.1186E-01 | -3.1013E-01 | 0 |
| 3 | 0 | -1.5246E-01 | -3.9093E-01 | 3.6156E-01 | 2.9763E-01 | -6.3883E-01 | 7.2071E-01 | 0 |
| 4 | 14.129 | 6.3364E-02 | -4.9512E-01 | 1.0393E+00 | -2.0033E+00 | 3.8375E+00 | -4.0867E+00 | 1.6907E+00 |
| 5 | -0.019719 | 6.4676E-02 | -2.3206E-01 | 3.1032E-02 | 9.3167E-01 | -2.3542E+00 | 2.3405E+00 | -8.884E-01 |
| 7 | -48.119 | 1.5915E-01 | -1.4659E+00 | 3.2325E+00 | -4.7837E+00 | 4.0793E+00 | -1.5888E+00 | 1.562E-01 |
| 8 | -8.9165 | 7.8868E-02 | -5.075E-01 | 9.2034E-01 | -1.0448E+00 | 7.4129E-01 | -2.9072E-01 | 4.4192E-02 |
| 9 | -5.9467 | 1.8961E-01 | -9.4785E-01 | 2.1338E+00 | -2.4481E+00 | 1.5748E+00 | -5.4859E-01 | 8.1226E-02 |
| 10 | -90 | -3.9291E-02 | -3.808E-02 | -1.2549E-01 | 1.5044E-01 | -4.0637E-02 | -1.7846E-02 | 1.0729E-02 |
| 11 | -6.2709 | -2.1617E-01 | 4.8859E-01 | -6.1926E-01 | 4.7357E-01 | -2.178E-01 | 5.3649E-02 | -5.4416E-03 |
| 12 | -3.3649 | -4.954E-02 | -4.5638E-02 | 2.8295E-01 | -2.4684E-01 | 9.3781E-02 | -1.6988E-02 | 1.2002E-03 |
| 13 | 90 | 8.1588E-02 | -1.8933E-01 | 1.2491E-01 | -4.4704E-02 | 9.4973E-03 | -1.1118E-03 | 5.4654E-05 |
| 14 | -5.6993 | -4.7351E-02 | -3.0041E-03 | 7.3871E-03 | -2.8235E-03 | 5.2577E-04 | -5.0156E-05 | 1.9479E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.71 | mm | 0.0537 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.55 | mm | 0.0524 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.31 | mm | 0.0105 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
