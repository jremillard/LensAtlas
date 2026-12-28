# Miniature camera lens, 5 elements, 4.03 mm, f/2.8

- lens: US8339718B1/embodiment-1
- source: US8339718B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.8
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.03 mm at f/2.8, with a
half field of 35.1 degrees.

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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.51305 | 0.553 | 1.544 / 55.9 | element 1, asphere |
| 2 | -28.2609 | -0.013 | air | asphere |
| 3 | infinity | 0.12 | air | stop |
| 4 | -3.7185 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | -18.5737 | 0.516 | air | asphere |
| 6 | -5.0817 | 0.354 | 1.64 / 23.3 | element 3, asphere |
| 7 | -21.9292 | 0.253 | air | asphere |
| 8 | -3.1071 | 0.84 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.87545 | 0.333 | air | asphere |
| 10 | -3.2082 | 0.361 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.47852 | 0.7 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.368 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.97732 | 2.0696E-01 | -2.0139E-01 | 1.9364E-01 | -1.84489E-01 | 1.09643E-01 | -1.04043E-01 |
| 2 | -90 | -6.90303E-02 | 3.43866E-02 | 6.39919E-03 | -1.28341E-01 | -1.66863E-01 | 3.3487E-01 |
| 4 | 4.14464 | 2.60325E-02 | 1.06813E-01 | 1.35118E-01 | -1.01126E+00 | 1.1056E+00 | 7.67375E-03 |
| 5 | -74.5171 | 2.41762E-02 | 4.10416E-02 | 4.47288E-02 | -7.92295E-01 | 1.41357E+00 | -1.2012E+00 |
| 6 | 37.6164 | -2.67235E-01 | -9.056E-02 | 2.03684E-01 | -4.48644E-01 | 2.27678E-01 | 0 |
| 7 | 52.081 | -2.1485E-01 | 1.87812E-02 | 4.27433E-02 | -4.13178E-02 | 3.54939E-02 | 0 |
| 8 | 1.30635 | -5.67398E-02 | 1.28426E-01 | -2.15965E-01 | 2.40336E-01 | -1.31608E-01 | 2.69116E-02 |
| 9 | -3.02797 | -1.01686E-01 | 1.19412E-01 | -1.01397E-01 | 5.67904E-02 | -1.64566E-02 | 1.60252E-03 |
| 10 | -33.6326 | -3.62189E-03 | -2.80657E-02 | 9.46298E-03 | -6.27482E-04 | -1.19854E-04 | 1.69389E-05 |
| 11 | -9.81397 | -4.99312E-02 | 1.38888E-02 | -5.18502E-03 | 1.25034E-03 | -1.74699E-04 | 1.08934E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.31 | mm | 0.0585 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.42 | mm | 0.0834 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.98 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.84 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
