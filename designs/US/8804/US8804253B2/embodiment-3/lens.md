# Miniature camera lens, 5 elements, 4.17 mm, f/2.5

- lens: US8804253B2/embodiment-3
- source: US8804253B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.5
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 4.17 mm at f/2.5, with a half field of 33.8
degrees.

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
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.163 | air | stop |
| 2 | 1.67847 | 0.543 | 1.544 / 55.9 | element 1, asphere |
| 3 | 91.2199 | 0.053 | air | asphere |
| 4 | -6.2189 | 0.275 | 1.634 / 23.8 | element 2, asphere |
| 5 | 7.1967 | 0.116 | air | asphere |
| 6 | 1.83142 | 0.3 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.08823 | 0.745 | air | asphere |
| 8 | 18.747 | 0.525 | 1.544 / 55.9 | element 4, asphere |
| 9 | -5.0366 | 0.386 | air | asphere |
| 10 | 5.0773 | 0.758 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.61295 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.705254 | -1.25467E-02 | -1.82267E-02 | -5.0525E-02 | 3.41161E-02 | -4.87213E-02 | 0 |
| 3 | -1 | -5.65578E-02 | -6.48656E-02 | -4.0819E-02 | 1.2856E-01 | -9.36928E-02 | 0 |
| 4 | -15 | 1.84461E-01 | -1.99966E-01 | 1.85573E-01 | -7.92357E-02 | 1.23022E-02 | 0 |
| 5 | -1 | 1.52644E-01 | 2.20685E-02 | -1.57059E-02 | -1.64554E-02 | 6.4985E-03 | 0 |
| 6 | -0.0395369 | -2.23941E-01 | 1.99159E-01 | -1.9104E-01 | 1.63121E-01 | -4.40342E-02 | 0 |
| 7 | -2.33181 | -1.15345E-01 | 3.18188E-02 | 3.54952E-02 | -4.41982E-02 | 3.08851E-02 | 5.62641E-03 |
| 8 | -1 | 2.02838E-03 | -4.03546E-03 | -7.92789E-02 | 1.0882E-01 | -6.40046E-02 | 1.31469E-02 |
| 9 | 2.09657 | -4.79242E-02 | 4.82762E-05 | 3.80681E-03 | 7.04317E-03 | -2.98579E-03 | 1.50779E-04 |
| 10 | -1 | -2.55879E-01 | 1.73881E-02 | 2.6769E-02 | -4.57554E-03 | 1.28609E-04 | -1.40231E-04 |
| 11 | -3.27323 | -1.5479E-01 | 6.77337E-02 | -2.34675E-02 | 5.19227E-03 | -6.41551E-04 | 3.25239E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.14 | mm | 0.0251 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.39 | mm | 0.155 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.35 | mm | 0.0588 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
