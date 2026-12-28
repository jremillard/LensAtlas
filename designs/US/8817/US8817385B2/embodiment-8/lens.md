# Miniature camera lens, 5 elements, 3.02 mm, f/2

- lens: US8817385B2/embodiment-8
- source: US8817385B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.02 mm at f/2, with a half
field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.208 | air | stop |
| 2 | 1.371 | 0.617 | 1.566 / 61.1 | element 1, asphere |
| 3 | 3.832 | 0.205 | air | asphere |
| 4 | 3.44 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.979 | 0.168 | air | asphere |
| 6 | -7.366 | 0.544 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.737 | 0.15 | air | asphere |
| 8 | -0.544 | 0.27 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.671 | 0.351 | air | asphere |
| 10 | -1.54 | 0.345 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.789 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.14146 | -3.141E-02 | 2.0453E-01 | -7.2649E-01 | 1.0597E+00 | -3.5984E-01 | -3.8798E-01 | 0 |
| 3 | -1 | -1.6154E-01 | 1.1064E-01 | -3.3423E-01 | -2.6321E-01 | 8.7194E-01 | -8.1092E-01 | 0 |
| 4 | -10.886 | -5.734E-01 | 2.7745E-01 | -1.3298E+00 | 1.5761E+00 | 4.6895E-01 | -1.1689E+00 | 0 |
| 5 | -2.6522 | -4.1738E-01 | 3.2427E-01 | -5.8923E-01 | 1.6144E-01 | 1.0373E+00 | -8.2685E-01 | 0 |
| 6 | -5.0219 | -1.1724E-01 | 2.7039E-01 | 8.3476E-02 | -3.9186E-01 | -1.2828E+00 | 3.4262E+00 | -2.1683E+00 |
| 7 | -0.56961 | 6.8319E-01 | -2.3378E-01 | 8.5827E-02 | 2.9671E-01 | -3.6318E-01 | 1.8045E-01 | -1.757E-02 |
| 8 | -2.159 | 7.562E-01 | -8.578E-01 | 7.8681E-01 | -6.529E-01 | 2.0263E-01 | 2.0209E-01 | -1.8528E-01 |
| 9 | -2.3135 | 3.7067E-01 | -3.1413E-01 | 1.8471E-01 | 5.6628E-02 | -7.8348E-02 | -4.4308E-02 | 3.2821E-02 |
| 10 | -17.042 | -1.5086E-01 | 1.0374E-01 | -9.373E-02 | 4.8269E-02 | 2.5056E-02 | -3.0686E-02 | 7.253E-03 |
| 11 | -0.29402 | -1.4055E-01 | 6.7994E-02 | -3.9761E-02 | 1.329E-02 | -1.3013E-03 | -5.184E-04 | 1.0914E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.8 | mm | 0.0624 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -26.51 | mm | 0.212 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.97 | mm | 0.0158 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
