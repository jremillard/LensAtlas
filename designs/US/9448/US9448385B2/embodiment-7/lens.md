# Miniature camera lens, 6 elements, 4.1 mm, f/2.17

- lens: US9448385B2/embodiment-7
- source: US9448385B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.17
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.1 mm at f/2.17, with a half field
of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.312 | air | stop |
| 2 | 1.476 | 0.561 | 1.544 / 55.9 | element 1, asphere |
| 3 | 17.478 | 0.05 | air | asphere |
| 4 | -44.461 | 0.23 | 1.614 / 25.6 | element 2, asphere |
| 5 | 5.517 | 0.484 | air | asphere |
| 6 | -29.812 | 0.323 | 1.608 / 25.7 | element 3, asphere |
| 7 | 7.608 | 0.219 | air | asphere |
| 8 | -2.764 | 0.5 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.457 | 0.08 | air | asphere |
| 10 | 3.431 | 0.32 | 1.64 / 23.3 | element 5, asphere |
| 11 | 3.07 | 0.674 | air | asphere |
| 12 | 3.076 | 0.38 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.35 | 0.4 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14786 | -1.3679E-02 | 7.1321E-02 | -2.3298E-01 | 3.1683E-01 | -1.9389E-01 | 0 | 0 |
| 3 | -70 | -6.6839E-02 | -1.1315E-01 | 6.4821E-01 | -1.1093E+00 | 8.044E-01 | -2.3146E-01 | 0 |
| 4 | -45.128 | -6.2028E-02 | -2.6503E-02 | 7.581E-01 | -1.5104E+00 | 1.2893E+00 | -3.814E-01 | 0 |
| 5 | -3.9136 | 3.5691E-03 | 7.7382E-02 | 1.8037E-01 | -4.388E-01 | 3.5743E-01 | 7.8605E-04 | 0 |
| 6 | 20 | -2.9785E-01 | 4.8995E-01 | -2.548E+00 | 6.8306E+00 | -1.0414E+01 | 8.2898E+00 | -2.6002E+00 |
| 7 | -1 | -1.9066E-01 | 2.3711E-01 | -8.6882E-01 | 1.6679E+00 | -1.8386E+00 | 1.0625E+00 | -2.3565E-01 |
| 8 | -14.13 | -7.1184E-03 | 7.1999E-02 | -1.0762E-01 | 4.9373E-02 | -5.9465E-03 | 0 | 0 |
| 9 | -1.1894 | 1.9567E-02 | -5.7436E-03 | 5.0723E-03 | 5.5165E-02 | -5.5016E-02 | 1.893E-02 | -2.267E-03 |
| 10 | -8.8256 | -1.0963E-01 | 4.1872E-02 | -3.2353E-02 | 7.8294E-03 | -5.4094E-04 | 0 | 0 |
| 11 | -35.301 | -6.1061E-02 | -3.7524E-03 | 9.4533E-03 | -1.0027E-02 | 4.5615E-03 | -8.733E-04 | 5.8399E-05 |
| 12 | -59.648 | -3.029E-01 | 1.66E-01 | -5.7537E-02 | 1.5206E-02 | -2.7784E-03 | 2.9732E-04 | -1.3907E-05 |
| 13 | -9.5775 | -1.7194E-01 | 9.3646E-02 | -4.0783E-02 | 1.258E-02 | -2.4611E-03 | 2.6681E-04 | -1.2028E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.98 | mm | 0.0638 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.94 | mm | 0.0795 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -69.74 | mm | 0.558 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.87 | mm | 0.039 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
