# Miniature camera lens, 5 elements, 3.34 mm, f/2.8

- lens: US8339718B1/embodiment-7
- source: US8339718B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 2.8
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.34 mm at f/2.8, with a
half field of 33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.40144 | 0.426 | 1.544 / 55.9 | element 1, asphere |
| 2 | 64.5452 | 0.006 | air | asphere |
| 3 | infinity | 0.079 | air | stop |
| 4 | -4.6725 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | -13.8201 | 0.432 | air | asphere |
| 6 | -3.1743 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | -18.7236 | 0.178 | air | asphere |
| 8 | -2.40449 | 0.668 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.67493 | 0.083 | air | asphere |
| 10 | 6.0737 | 0.405 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.77835 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.03686 | 2.79504E-01 | -4.4842E-01 | 3.73228E-01 | -1.77527E-01 | -9.70753E-01 | -4.10824E-01 | 1.49141E+00 |
| 2 | -1 | -3.09574E-01 | 4.85731E-01 | -1.79422E+00 | 3.83953E+00 | -3.93405E+00 | 1.03977E+00 | 0 |
| 4 | -29 | -2.93006E-01 | 1.01696E+00 | -2.09176E+00 | 3.69732E+00 | -1.41821E+00 | -2.43807E+00 | -7.49463E-04 |
| 5 | -1 | -1.05373E-01 | 4.77876E-01 | 2.36327E-02 | -2.56363E+00 | 6.38885E+00 | -5.05707E+00 | 1.36913E-03 |
| 6 | 6.94765 | -5.841E-01 | 2.50977E-01 | 1.04437E-01 | 6.57281E-01 | -7.63185E-01 | 4.92743E-01 | -4.91015E-03 |
| 7 | 10 | -5.67986E-01 | 7.99772E-01 | -7.65057E-01 | 8.3443E-01 | -4.58229E-01 | 1.25577E-01 | 0 |
| 8 | -15.3176 | -3.71876E-01 | 9.64785E-01 | -1.2036E+00 | 1.0529E+00 | -7.15917E-01 | 2.56687E-01 | -3.05899E-02 |
| 9 | -3.53211 | -2.77664E-01 | 5.02262E-01 | -4.92757E-01 | 4.03981E-01 | -2.12186E-01 | 3.70404E-02 | 6.4133E-04 |
| 10 | 0 | -6.5525E-02 | 7.84463E-03 | 3.38241E-02 | -4.43906E-02 | 2.94581E-02 | -1.00083E-02 | 1.31853E-03 |
| 11 | -5.89595 | -1.28404E-01 | 1.09334E-01 | -6.88197E-02 | 2.62602E-02 | -5.38047E-03 | 4.40965E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.25 | mm | 0.09 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.07 | mm | 0.0486 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.69 | mm | 0.0135 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
