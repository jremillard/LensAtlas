# Miniature camera lens, 5 elements, 2.25 mm, f/1.8

- lens: US8780466B2/embodiment-1
- source: US8780466B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.25
- f_number: 1.8
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.25 mm at f/1.8, with a
half field of 33.6 degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.124 | air | stop |
| 2 | 1.372 | 0.384 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.923 | 0.123 | air | asphere |
| 4 | 1.204 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 0.941 | 0.109 | air | asphere |
| 6 | 1.969 | 0.588 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.258 | 0.228 | air | asphere |
| 8 | -0.415 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.705 | 0.036 | air | asphere |
| 10 | 0.909 | 0.632 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.041 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.244 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.53491 | -3.0628E-02 | 2.9527E-01 | -1.8476E+00 | 4.681E+00 | -5.4952E+00 | 8.5519E-02 | 0 |
| 3 | -30 | -1.3787E-01 | -2.6469E-01 | -2.8982E-01 | -1.2064E+00 | 6.1352E-01 | -1.2268E-01 | 0 |
| 4 | -10.391 | -7.0989E-01 | -2.3733E-01 | 1.3079E+00 | -6.2759E+00 | 4.4486E+00 | 7.8495E-02 | 0 |
| 5 | -5.5835 | -6.5512E-01 | 3.2511E-01 | -6.2376E-01 | -5.5261E-01 | 7.416E-01 | -3.0236E-01 | 0 |
| 6 | -21.354 | -7.2741E-02 | -4.2778E-01 | -2.1413E-01 | 7.5821E-01 | -1.764E+00 | 1.9706E+00 | -1.818E+00 |
| 7 | -0.31963 | -1.6475E-01 | 5.3229E-02 | -7.7508E-01 | 4.0123E-01 | 2.4886E+00 | -2.5229E+00 | 0 |
| 8 | -2.5791 | -3.0664E-01 | -5.711E-01 | 1.3781E+00 | -1.511E+00 | 1.0429E+00 | 2.2227E+00 | -2.7471E+00 |
| 9 | -0.77446 | 4.9501E-01 | -5.5834E-01 | 2.9618E-01 | 3.3761E-01 | -1.9702E-01 | -2.9144E-01 | 3.4863E-01 |
| 10 | -8.425 | -2.5297E-01 | 1.726E-02 | -7.4009E-02 | 3.4758E-02 | 3.1877E-02 | 3.3125E-02 | -2.6133E-02 |
| 11 | -4.8793 | -1.1951E-01 | 2.0933E-02 | -1.1167E-02 | 1.0392E-02 | -5.6153E-03 | 1.2907E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.25 | mm | 0.009 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.06 | mm | 0.0565 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.55 | mm | 0.0764 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.51 | mm | 0.0121 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.37 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
