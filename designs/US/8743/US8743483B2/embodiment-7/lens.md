# Miniature camera lens, 6 elements, 3.63 mm, f/2.08

- lens: US8743483B2/embodiment-7
- source: US8743483B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.08
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.63 mm at f/2.08, with a half field of
38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.736 | 0.25 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.267 | 0.04 | air | asphere |
| 3 | 1.389 | 0.537 | 1.544 / 55.9 | element 2, asphere |
| 4 | -39.445 | 0.01 | air | asphere |
| 5 | infinity | 0.77 | air | stop |
| 6 | -2.252 | 0.255 | 1.64 / 23.3 | element 3, asphere |
| 7 | -6.076 | 0.111 | air | asphere |
| 8 | 2.059 | 0.312 | 1.64 / 23.3 | element 4, asphere |
| 9 | 2.985 | 0.224 | air | asphere |
| 10 | -6.572 | 0.38 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.356 | 0.068 | air | asphere |
| 12 | 2.378 | 0.449 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.813 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.4583 | -5.0676E-02 | -2.1357E-02 | 4.1593E-02 | -9.2223E-02 | 8.1211E-02 | -2.3612E-02 | 0 |
| 2 | -1 | -1.7655E-01 | 1.0766E-03 | 1.1318E-01 | -2.344E-01 | 2.5916E-01 | -1.0098E-01 | 0 |
| 3 | -2.1102 | -2.1804E-02 | 2.8811E-02 | 7.0336E-04 | 2.9766E-02 | -4.8129E-03 | 0 | 0 |
| 4 | -100 | -2.3117E-02 | 4.2787E-02 | -1.0597E-01 | 1.3272E-01 | -5.6427E-02 | 0 | 0 |
| 6 | 3.6969 | -3.7784E-02 | -5.1217E-02 | -1.6249E-01 | 6.5155E-01 | -5.3041E-01 | 1.51E-01 | 0 |
| 7 | 14.318 | -1.276E-01 | -1.7491E-01 | 2.5528E-01 | -6.5006E-02 | 1.5098E-02 | -8.8502E-03 | 0 |
| 8 | -1.8822 | -4.7896E-02 | -1.7724E-01 | 1.2932E-01 | -1.1913E-02 | -1.7643E-02 | 4.2603E-03 | 0 |
| 9 | -19.986 | 1.6464E-01 | -3.4609E-01 | 1.8473E-01 | 4.106E-03 | -4.0473E-02 | 1.437E-02 | -1.6034E-03 |
| 10 | -21.565 | 3.6116E-01 | -3.5004E-01 | 1.3329E-01 | -1.4155E-02 | -7.4782E-03 | 2.8094E-03 | -2.8441E-04 |
| 11 | -3.8835 | 4.1121E-01 | -2.7196E-01 | 7.9963E-02 | -8.1629E-03 | -1.1119E-03 | 3.0167E-04 | -1.6895E-05 |
| 12 | -20.44 | -1.7947E-01 | 5.5812E-02 | 1.8734E-02 | -1.476E-02 | 3.436E-03 | -3.5187E-04 | 1.3353E-05 |
| 13 | -5.1068 | -1.6299E-01 | 9.4978E-02 | -4.0506E-02 | 1.0994E-02 | -1.8348E-03 | 1.7442E-04 | -7.2209E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.26 | mm | 0.0741 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.17 | mm | 0.0734 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
