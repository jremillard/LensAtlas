# Miniature camera lens, 5 elements, 4.5 mm, f/2.45

- lens: US8379324B2/table-13
- source: US8379324B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 2.45
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.5 mm at f/2.45, with a half field of
32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.59669 | 0.748 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.3044 | 0.04 | air | asphere |
| 3 | infinity | 0.067 | air | stop |
| 4 | -15.7509 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.70683 | 0.398 | air | asphere |
| 6 | -19.5312 | 0.303 | 1.634 / 23.8 | element 3, asphere |
| 7 | -10.2953 | 0.565 | air | asphere |
| 8 | -4.7079 | 0.765 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.24737 | 0.61 | air | asphere |
| 10 | -1.16694 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | -13.6054 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.182 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.638905 | 1.98831E-02 | 2.26866E-02 | -3.85164E-02 | 5.41141E-02 | -3.53269E-02 | 8.81495E-03 | 0 |
| 2 | -1 | 5.58766E-02 | -3.30644E-02 | 2.85439E-02 | -4.06475E-02 | 3.86308E-02 | -1.39844E-02 | 0 |
| 4 | 3 | 4.97593E-02 | -4.89253E-03 | -2.45694E-02 | 9.64193E-02 | -1.39896E-01 | 8.44376E-02 | 0 |
| 5 | -1 | 1.37048E-03 | 3.50307E-02 | 7.96323E-03 | -4.57772E-02 | 5.34506E-02 | -5.02024E-04 | 0 |
| 6 | -40 | -1.96079E-01 | 2.20981E-02 | -1.39082E-01 | 5.22288E-02 | 2.56772E-02 | 2.50159E-04 | 0 |
| 7 | -1 | -1.49086E-01 | 4.29332E-02 | -8.21071E-02 | 6.42961E-02 | -2.17038E-02 | 1.56627E-02 | 0 |
| 8 | -8.21067 | -9.43368E-02 | 4.63557E-02 | 1.25029E-02 | -1.7087E-02 | 6.63112E-03 | -1.29311E-03 | 0 |
| 9 | -0.74187 | 3.53659E-02 | -1.01167E-02 | 3.31653E-02 | -1.21002E-02 | 1.04455E-03 | 2.28381E-05 | 0 |
| 10 | -1.64207 | 1.1477E-01 | -4.22375E-02 | 7.53931E-03 | -6.77923E-04 | 5.42692E-05 | -3.44482E-06 | 7.42044E-09 |
| 11 | -1 | 2.54914E-02 | -1.51341E-02 | 1.9934E-03 | 1.58247E-05 | -2.62516E-05 | -2.31161E-06 | 7.01646E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.62 | mm | 0.029 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.91 | mm | 0.271 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.37 | mm | 0.019 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
