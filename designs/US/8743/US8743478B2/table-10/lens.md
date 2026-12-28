# Miniature camera lens, 5 elements, 4.53 mm, f/3.22

- lens: US8743478B2/table-10
- source: US8743478B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: 3.22
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.53 mm at f/3.22, with a half field of
29.2 degrees.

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
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.51416 | 0.577 | 1.544 / 55.9 | element 1, asphere |
| 2 | 17.54386 | 0.074 | air | asphere |
| 3 | infinity | 0.102 | air | stop |
| 4 | 17.737217 | 0.3 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.208734 | 0.189 | air | asphere |
| 6 | -15.360763 | 0.78 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.790952 | 0.287 | air | asphere |
| 8 | 12.987013 | 0.4 | 1.607 / 26.6 | element 4, asphere |
| 9 | -90.09009 | 0.559 | air | asphere |
| 10 | -10.474284 | 0.867 | 1.535 / 56.3 | element 5, asphere |
| 11 | 2.581608 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.433467 | -4.31086E-03 | 1.17717E-02 | -2.12038E-02 | 3.6617E-02 | -1.25855E-02 | 0 | 0 |
| 2 | -15.5764 | -1.92155E-02 | 2.62316E-02 | 3.7966E-02 | -8.77626E-02 | 4.73149E-02 | 0 | 0 |
| 4 | -222.007 | -1.46656E-01 | 1.43155E-01 | -1.78028E-01 | 3.53989E-01 | -4.03871E-01 | 0 | 0 |
| 5 | 1.36817 | -1.38578E-01 | 8.33036E-02 | -1.57603E-02 | -2.21605E-02 | 2.34487E-01 | 0 | 0 |
| 6 | -20 | -8.33916E-02 | -2.05246E-01 | 5.19052E-01 | -1.21057E+00 | 1.39276E+00 | 0 | 0 |
| 7 | -3.38929 | -1.09889E-01 | -3.96557E-02 | 5.13883E-02 | -7.41303E-03 | 1.00431E-02 | 0 | 0 |
| 8 | -20 | -4.83088E-02 | -4.77036E-02 | 8.46369E-02 | -1.69914E-02 | -1.09091E-02 | 3.31574E-03 | 0 |
| 9 | 20 | -3.12307E-02 | -2.99784E-02 | 7.67749E-02 | -4.2853E-02 | 1.23684E-02 | -1.91642E-03 | 0 |
| 10 | -20 | -1.98321E-01 | 3.36464E-02 | 1.88927E-02 | -2.75259E-03 | -3.93993E-03 | -8.14534E-04 | 8.6702E-04 |
| 11 | -10.5408 | -9.13884E-02 | 2.78482E-02 | -6.62067E-03 | 7.01131E-04 | 2.85277E-05 | -2.24962E-05 | 2.18414E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.01 | mm | 0.0321 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.13 | mm | 0.049 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.72 | mm | 0.15 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.79 | mm | 0.0303 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
