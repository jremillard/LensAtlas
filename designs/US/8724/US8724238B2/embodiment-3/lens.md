# Miniature camera lens, 5 elements, 3.39 mm, f/2.35

- lens: US8724238B2/embodiment-3
- source: US8724238B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 2.35
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.39 mm at f/2.35, with a
half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.409 | 0.504 | 1.544 / 55.9 | element 1, asphere |
| 2 | -23.91 | 0.015 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.237 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.138 | 0.374 | air | asphere |
| 6 | -6.123 | 0.673 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.809 | 0.147 | air | asphere |
| 8 | -0.491 | 0.26 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.597 | 0.315 | air | asphere |
| 10 | -1.183 | 0.744 | 1.544 / 55.9 | element 5, asphere |
| 11 | -24.271 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.16533 | -1.6225E-02 | 1.5377E-01 | -6.0396E-01 | 1.1094E+00 | -8.4494E-01 | 3.6392E-02 | 0 |
| 2 | -1 | -5.0857E-02 | 2.6527E-01 | -3.2586E-01 | -4.7875E-01 | 8.5272E-01 | -2.9772E-01 | 0 |
| 4 | 1.0044 | -3.2361E-01 | 7.2004E-01 | -1.5086E+00 | 1.1561E+00 | 5.9571E-01 | -1.6794E+00 | 0 |
| 5 | -0.61182 | -2.345E-01 | 5.6191E-01 | -7.6391E-01 | 2.9298E-01 | 1.6097E+00 | -2.2188E+00 | 0 |
| 6 | -1 | -9.1792E-02 | -9.6092E-02 | 3.1323E-01 | -1.4024E-02 | -9.8942E-01 | 3.247E+00 | -2.5869E+00 |
| 7 | -0.42052 | 5.0616E-01 | -1.8791E-01 | 2.0679E-02 | 3.0249E-01 | -3.3886E-01 | 2.0068E-01 | -1.1482E-02 |
| 8 | -1.7326 | 6.3783E-01 | -6.7234E-01 | 8.8279E-01 | -6.9813E-01 | 1.1243E-01 | 1.6183E-01 | -8.1035E-02 |
| 9 | -1.8043 | 3.5682E-01 | -2.6855E-01 | 1.9884E-01 | 5.5897E-02 | -7.7366E-02 | -4.4452E-02 | 3.0976E-02 |
| 10 | -7.9823 | -1.0638E-01 | 1.0374E-01 | -1.0587E-01 | 4.8334E-02 | 2.2787E-02 | -3.1527E-02 | 8.6619E-03 |
| 11 | -1 | -3.8615E-02 | 3.3452E-02 | -3.192E-02 | 1.1717E-02 | -1.2611E-03 | -3.0822E-04 | 6.232E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.98 | mm | 0.0318 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -90.6 | mm | 0.725 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
