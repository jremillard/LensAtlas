# Miniature camera lens, 5 elements, 2.51 mm, f/1.76

- lens: US12372742B2/table-2
- source: US12372742B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.51
- f_number: 1.76
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Wide-field imaging lens
and optical image capturing device for electronic mobile devices". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.51 mm at f/1.76, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.009123 | air | stop |
| 2 | 13.899 | 0.417 | 1.545 / 55.93 | element 1, asphere |
| 3 | -3.122 | 0.048 | air | asphere |
| 4 | 2.037 | 0.3 | 1.64 / 25.53 | element 2, asphere |
| 5 | 1.052 | 0.168 | air | asphere |
| 6 | 2.385 | 0.739 | 1.545 / 55.93 | element 3, asphere |
| 7 | -15.983 | 0.219 | air | asphere |
| 8 | -2.571 | 0.661 | 1.545 / 55.93 | element 4, asphere |
| 9 | -0.747 | 0.048 | air | asphere |
| 10 | 1.608 | 0.431 | 1.636 / 23.97 | element 5, asphere |
| 11 | 0.649 | 0.82 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1000 | 6.2783E-02 | -1.8829E-01 | 2.6886E-01 | -5.9394E-01 | 5.0925E-01 | 3.1696E-01 | -7.2147E-01 |
| 3 | -12.1837 | 4.8012E-02 | -2.1951E-01 | -1.5985E-01 | 3.9435E-01 | -2.8561E-01 | 2.2614E-01 | -3.4762E-01 |
| 4 | 4.1093 | -3.7127E-01 | 2.3689E-01 | -6.1864E-01 | -1.6241E-01 | 9.9785E-01 | -7.0288E-01 | -2.9679E-01 |
| 5 | -6.6654 | -5.9313E-02 | 4.7489E-02 | -3.7619E-01 | 2.7719E-01 | 1.7441E-01 | -2.6501E-01 | 8.2874E-02 |
| 6 | -8.7159 | -2.1985E-01 | 3.2653E-01 | -7.0086E-01 | 3.818E-01 | 6.5082E-01 | -8.0826E-01 | 2.4278E-01 |
| 7 | 144.0256 | -1.2644E-01 | 9.7946E-03 | -4.4691E-02 | 4.0122E-02 | 8.2771E-03 | -1.8617E-02 | 2.9867E-03 |
| 8 | 2.5682 | 1.0996E-01 | -4.8356E-02 | 1.60366E-01 | -1.8876E-02 | -1.2348E-01 | 9.0242E-02 | -2.1497E-02 |
| 9 | -3.6062 | -1.1304E-01 | 9.3071E-02 | 3.3318E-02 | -9.689E-03 | 5.534E-02 | -6.6785E-02 | 1.8646E-02 |
| 10 | -5.303 | -8.854E-02 | -3.4784E-02 | 4.2089E-02 | -1.1689E-02 | -1.3645E-02 | 1.1041E-02 | -2.2954E-03 |
| 11 | -4.1422 | -6.193E-02 | -1.1321E-02 | 2.6973E-02 | -1.8368E-02 | 6.7464E-03 | -1.2739E-03 | 9.4602E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.51 | mm | 0.01 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.72 | mm | 0.0378 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.86 | mm | 0.0309 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.71 | mm | 0.0137 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.08 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
