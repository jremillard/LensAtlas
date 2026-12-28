# Miniature camera lens, 6 elements, 3.55 mm, f/2.3

- lens: US9429737B2/embodiment-3
- source: US9429737B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.3
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.55 mm at f/2.3, with a half field
of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.574 | 0.346 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.806 | 0.092 | air | asphere |
| 3 | infinity | -0.025 | air | stop |
| 4 | 1.524 | 0.385 | 1.535 / 56.3 | element 2, asphere |
| 5 | 3.157 | 0.175 | air | asphere |
| 6 | -47.338 | 0.401 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.701 | 0.203 | air | asphere |
| 8 | -0.995 | 0.384 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.084 | 0.05 | air | asphere |
| 10 | 1.675 | 0.271 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.917 | 0.539 | air | asphere |
| 12 | 2.072 | 0.759 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.419 | 0.492 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.0516 | -4.578E-02 | 6.2555E-02 | -1.1436E-01 | 8.4659E-02 | -4.4091E-02 | 0 | 0 |
| 2 | -20 | -2.7783E-01 | 8.2816E-01 | -1.4711E+00 | 1.3255E+00 | -5.0718E-01 | 0 | 0 |
| 4 | -6.9413 | -2.55E-01 | 6.0931E-01 | -1.435E+00 | 1.3215E+00 | -6.0009E-01 | 0 | 0 |
| 5 | -2.4089 | -2.3385E-01 | -1.9765E-01 | -2.797E-02 | -2.0127E-01 | 5.0831E-02 | 4.4139E-01 | 0 |
| 6 | 3 | -1.9707E-01 | -1.4305E-01 | -2.6778E-01 | 5.3741E-03 | -2.2991E-02 | 5.4529E-01 | 0 |
| 7 | 1.6846 | -1.9899E-01 | -7.1543E-02 | 8.0587E-02 | 1.121E-01 | -2.618E-01 | 1.6534E-01 | 0 |
| 8 | -2.2294 | -2.5792E-01 | 9.9928E-02 | 5.476E-01 | -6.7341E-01 | 4.6885E-01 | -1.6181E-01 | 0 |
| 9 | 2.1292 | -2.0725E-01 | 3.0706E-01 | -2.1587E-02 | -9.5863E-02 | 1.1108E-01 | -2.4769E-02 | 0 |
| 10 | -7.8245 | 7.8826E-02 | -1.9025E-01 | 9.2275E-02 | -3.0406E-02 | -9.285E-04 | 2.3757E-03 | 0 |
| 11 | 3 | 1.7557E-01 | -3.8131E-01 | 3.0878E-01 | -1.7157E-01 | 6.0698E-02 | -1.1501E-02 | 8.6055E-04 |
| 12 | -9.1879 | -1.9002E-01 | 3.5324E-02 | 1.8523E-02 | -1.0336E-02 | 2.2036E-03 | -2.3069E-04 | 9.7129E-06 |
| 13 | -3.3478 | -1.8222E-01 | 9.7623E-02 | -4.2574E-02 | 1.2934E-02 | -2.4524E-03 | 2.5592E-04 | -1.1161E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 38.26 | mm | 0.306 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.09 | mm | 0.0407 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.4 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.16 | mm | 0.0413 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14 | mm | 0.112 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
