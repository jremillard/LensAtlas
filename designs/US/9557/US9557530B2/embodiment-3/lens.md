# Miniature camera lens, 6 elements, 3.3 mm, f/2.25

- lens: US9557530B2/embodiment-3
- source: US9557530B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: 2.25
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.3 mm at f/2.25, with a half field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.242 | 0.333 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.612 | 0.052 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 1.383 | 0.245 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.61 | 0.065 | air | asphere |
| 6 | 1.538 | 0.225 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.931 | 0.286 | air | asphere |
| 8 | -114.374 | 0.693 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.139 | 0.072 | air | asphere |
| 10 | -0.713 | 0.474 | 1.639 / 23.5 | element 5, asphere |
| 11 | -1.399 | 0.035 | air | asphere |
| 12 | 1.556 | 0.884 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.236 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.707 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.75347 | -4.321E-02 | 2.3746E-02 | -1.174E-01 | 1.7877E-01 | -1.7396E-01 | 5.0878E-02 | -6.0168E-08 |
| 2 | -17.808 | -1.2931E-01 | -3.6051E-02 | 5.4378E-03 | 2.5162E-01 | -5.3835E-01 | 3.2564E-01 | 4.1672E-10 |
| 4 | -3.6468 | -4.6417E-02 | -5.5656E-02 | -2.4889E-01 | 2.3123E-01 | 2.9077E-01 | -4.0315E-01 | -3.0448E-06 |
| 5 | 1.8147 | -2.7617E-01 | 1.4464E-01 | -7.6965E-01 | 3.4957E-01 | 8.0385E-01 | -7.8186E-01 | -9.0497E-07 |
| 6 | 1.2361 | -3.8544E-01 | 2.7644E-01 | -8.6328E-01 | 1.0811E+00 | -5.9833E-01 | 8.9531E-02 | 1.3144E-02 |
| 7 | -6.4641 | -3.1241E-02 | -4.4831E-02 | -2.2479E-01 | 6.9417E-01 | -6.8066E-01 | 2.0453E-01 | -1.771E-02 |
| 8 | 20 | -4.5075E-02 | -7.6487E-02 | 1.4712E-01 | -2.6982E-01 | -1.5778E-02 | 5.6279E-01 | -3.9628E-01 |
| 9 | -6.6185 | -1.9083E-01 | 1.2441E-02 | -4.4735E-02 | 1.0921E-01 | -5.6461E-02 | 1.0965E-02 | -6.5371E-04 |
| 10 | -4.982 | -2.3994E-01 | 6.3469E-01 | -1.4894E+00 | 2.1897E+00 | -1.7459E+00 | 7.127E-01 | -1.2578E-01 |
| 11 | -14.934 | -3.815E-01 | 7.9716E-01 | -1.0276E+00 | 8.5482E-01 | -4.0602E-01 | 9.92E-02 | -9.6715E-03 |
| 12 | -0.34139 | -4.947E-01 | 4.4669E-01 | -3.9405E-01 | 2.3698E-01 | -8.2845E-02 | 1.5247E-02 | -1.1599E-03 |
| 13 | -3.927 | -1.0692E-01 | 5.6421E-02 | -2.5291E-02 | 7.5999E-03 | -1.4531E-03 | 1.5923E-04 | -7.539E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 22.06 | mm | 0.176 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.07 | mm | 0.105 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.56 | mm | 0.0925 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.12 | mm | 0.025 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -300.46 | mm | 2.4 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
