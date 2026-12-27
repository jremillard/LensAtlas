# Miniature camera lens, 9 elements, 5.8 mm, f/2.2

- lens: US11016272B2/example-8
- source: US11016272B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.8
- f_number: 2.2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 9 elements and
18 aspheric surfaces. The focal length is 5.8 mm at f/2.2, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.653 | 0.662 | 1.5443 / 55.9 | element 1, asphere |
| 2 | 43.434 | 0.04 | air | stop, asphere |
| 3 | 4.181 | 0.276 | 1.6707 / 19.2 | element 2, asphere |
| 4 | 2.728 | 0.423 | air | asphere |
| 5 | 14.68 | 0.547 | 1.5443 / 55.9 | element 3, asphere |
| 6 | -13.286 | 0.129 | air | asphere |
| 7 | -12.003 | 0.375 | 1.5443 / 55.9 | element 4, asphere |
| 8 | -9.497 | 0.206 | air | asphere |
| 9 | -13.718 | 0.265 | 1.5443 / 55.9 | element 5, asphere |
| 10 | -18.445 | 0.05 | air | asphere |
| 11 | -15.366 | 0.321 | 1.5443 / 55.9 | element 6, asphere |
| 12 | -5.113 | 0.073 | air | asphere |
| 13 | -3.881 | 0.265 | 1.6707 / 19.2 | element 7, asphere |
| 14 | -4.231 | 0.196 | air | asphere |
| 15 | -12.893 | 0.8 | 1.5443 / 55.9 | element 8, asphere |
| 16 | -21.566 | 0.535 | air | asphere |
| 17 | 62.744 | 0.765 | 1.5443 / 55.9 | element 9, asphere |
| 18 | 2.546 | 0.3 | air | asphere |
| 19 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.522 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.02946 | -2.563E-03 | -1.649E-03 | 1.166E-03 | -1.044E-03 | 3.209E-04 | 6.07E-05 | -3.576E-05 |
| 2 | 0 | -1.994E-02 | 2.742E-02 | -1.928E-02 | 6.64E-03 | -6.688E-04 | 3.147E-05 | -7.009E-05 |
| 3 | -5.839 | -4.125E-02 | 3.256E-02 | -2.154E-02 | 5.737E-03 | 2.367E-03 | -1.68E-03 | 2.128E-04 |
| 4 | -9.739 | 1.933E-02 | -2.544E-02 | 1.551E-02 | -7.622E-03 | 3.276E-03 | 5.081E-04 | -3.735E-04 |
| 5 | 0 | -1.056E-02 | -8.155E-03 | 5.716E-03 | -8.53E-03 | 6.37E-03 | 7.315E-04 | -7.88E-04 |
| 6 | 0 | -2.912E-02 | -1.542E-02 | 1.42E-03 | 2.19E-03 | 4.396E-04 | 5.134E-04 | -2.169E-04 |
| 7 | 0 | -3.577E-02 | -1.505E-02 | 4.866E-03 | 3.375E-04 | 4.119E-04 | 1.732E-04 | -5.29E-05 |
| 8 | 0 | -3.882E-02 | -1.58E-02 | 1.465E-03 | 2.086E-03 | 8.218E-05 | -3.368E-04 | 2.193E-05 |
| 9 | 0 | -1.852E-02 | -3.462E-02 | -9.709E-04 | 6.087E-04 | 9.767E-04 | 3.618E-04 | -3.647E-04 |
| 10 | 0 | -5.683E-02 | -1.822E-02 | 6.578E-04 | 2.707E-03 | 1.797E-04 | -1.608E-04 | 3.077E-05 |
| 11 | 0 | -8.87E-02 | -6.111E-03 | 7.671E-03 | 1.063E-03 | 1.757E-04 | 4.485E-05 | -7.992E-05 |
| 12 | 0 | -4.02E-02 | 8.729E-03 | -2.971E-05 | 4.499E-04 | 6.343E-05 | -1.129E-05 | -1.281E-05 |
| 13 | 1.521 | -2.949E-02 | 3.226E-02 | -1.597E-02 | 5.268E-03 | -1.002E-03 | 9.8E-05 | -2.626E-06 |
| 14 | -10.06 | -2.214E-02 | 1.842E-02 | -1.123E-02 | 3.65E-03 | -5.106E-04 | 2.445E-05 | 3.469E-07 |
| 15 | 0.5888 | 2.378E-02 | -1.322E-02 | -3.466E-05 | 4.148E-04 | -1.056E-04 | 3.079E-05 | -3.031E-06 |
| 16 | 0 | 1.172E-02 | -2.451E-03 | -6.775E-04 | 1.926E-04 | -1.343E-05 | -4.784E-09 | 2.064E-08 |
| 17 | 9.633 | -7.846E-02 | 1.807E-02 | -2.255E-03 | 2.127E-04 | -1.506E-05 | 6.413E-07 | -1.215E-08 |
| 18 | -4.676 | -5.069E-02 | 1.433E-02 | -2.879E-03 | 3.597E-04 | -2.626E-05 | 1.026E-06 | -1.657E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.163 | mm | 0.0413 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.667 | mm | 0.101 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.902 | mm | 0.103 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 79.377 | mm | 0.635 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -100.33 | mm | 0.803 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.924 | mm | 0.111 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 100.69 | mm | 0.806 | printed | TABLE-US-00015 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -60.884 | mm | 0.487 | printed | TABLE-US-00015 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -4.896 | mm | 0.0392 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element7` (calculated -100.497). The patent means something else, or the number was misread.
