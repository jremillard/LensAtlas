# Miniature camera lens, 6 elements, 5.82 mm, f/1.45

- lens: US9977224B2/embodiment-1
- source: US9977224B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.82
- f_number: 1.45
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.82 mm at f/1.45, with a half field of 23.7 degrees.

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
- Half field: 23.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.245 | 1.8 | 1.535 / 55.8 | element 1, asphere |
| 2 | -5.337 | 0.132 | air | asphere |
| 3 | infinity | 0.033 | air | stop |
| 4 | -3.289 | 0.217 | 1.671 / 19.5 | element 2, asphere |
| 5 | -7.072 | 0.032 | air | asphere |
| 6 | 7.61 | 0.428 | 1.535 / 55.8 | element 3, asphere |
| 7 | 3.552 | 0.986 | air | asphere |
| 8 | 62.858 | 0.332 | 1.639 / 23.3 | element 4, asphere |
| 9 | 16.358 | 0.096 | air | asphere |
| 10 | -8.725 | 0.403 | 1.515 / 56.5 | element 5, asphere |
| 11 | 10.513 | 0.05 | air | asphere |
| 12 | 5.132 | 1 | 1.639 / 23.3 | element 6, asphere |
| 13 | 5.885 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.3122 | 1.2002E-02 | -1.7371E-03 | 1.1928E-03 | -2.8788E-04 | 5.367E-06 | 0 | 0 |
| 2 | 5.6214 | 8.9744E-02 | -5.4131E-02 | 1.9192E-02 | -3.6228E-03 | 2.9533E-04 | 0 | 0 |
| 4 | -10.391 | 2.44E-01 | -2.0886E-01 | 9.5009E-02 | -2.0596E-02 | 1.7734E-03 | 0 | 0 |
| 5 | 19.173 | 3.6588E-01 | -2.2793E-01 | 2.486E-02 | 3.7796E-02 | -9.241E-03 | 0 | 0 |
| 6 | -35.791 | 1.9174E-01 | -5.7826E-02 | -8.237E-02 | 7.4505E-02 | -1.5771E-02 | -1.3313E-04 | 0 |
| 7 | -22.39 | 4.6182E-02 | 1.8916E-02 | -4.7889E-02 | 2.8109E-02 | -6.6234E-03 | 0 | 0 |
| 8 | -90 | -1.3626E-01 | 1.0408E-01 | -1.6734E-01 | 1.4673E-01 | -8.8781E-02 | 2.2879E-02 | 0 |
| 9 | 70.391 | -2.9257E-01 | 3.1066E-01 | -3.3447E-01 | 2.5471E-01 | -1.1315E-01 | 2.1227E-02 | 0 |
| 10 | -0.21724 | -1.9601E-01 | 2.285E-01 | -2.2493E-01 | 1.7462E-01 | -7.783E-02 | 1.355E-02 | 0 |
| 11 | -13.995 | -3.2794E-02 | 1.0855E-02 | 3.3426E-03 | -6.4941E-03 | 2.2008E-03 | -2.5089E-04 | 0 |
| 12 | -26.841 | -5.29E-02 | -2.2307E-02 | 5.0558E-02 | -3.4376E-02 | 1.1692E-02 | -1.9832E-03 | 1.3293E-04 |
| 13 | 4.9107 | -5.2188E-02 | 3.7723E-03 | 1.2067E-03 | -8.2835E-04 | 1.7078E-04 | -1.1495E-05 | -2.0067E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.82 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.38 | mm | 0.075 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.93 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -34.72 | mm | 0.278 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.2 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 41.36 | mm | 0.331 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
