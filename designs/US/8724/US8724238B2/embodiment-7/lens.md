# Miniature camera lens, 5 elements, 3.18 mm, f/2.6

- lens: US8724238B2/embodiment-7
- source: US8724238B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.18
- f_number: 2.6
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.18 mm at f/2.6, with a
half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.085 | air | stop |
| 2 | 1.29 | 0.543 | 1.544 / 55.9 | element 1, asphere |
| 3 | -32.516 | 0.083 | air | asphere |
| 4 | -26.9 | 0.266 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.767 | 0.259 | air | asphere |
| 6 | -2.114 | 0.572 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.693 | 0.168 | air | asphere |
| 8 | -0.6 | 0.25 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.855 | 0.41 | air | asphere |
| 10 | -1.196 | 0.399 | 1.544 / 55.9 | element 5, asphere |
| 11 | -38.461 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.034911 | -1.7325E-02 | 1.0326E-01 | -5.8894E-01 | 9.4208E-01 | -6.1037E-01 | -1.6699E+00 | 0 |
| 3 | -1 | -2.8497E-01 | -1.3869E-02 | -5.1011E-01 | -4.4222E-01 | 1.2908E+00 | -1.2066E+00 | 0 |
| 4 | -1 | -5.2426E-01 | 3.7889E-01 | -1.4628E+00 | 1.5499E+00 | 4.0778E-01 | -4.7902E-01 | 0 |
| 5 | 2.9661 | -3.3742E-01 | 3.084E-01 | -6.774E-01 | 1.5954E-01 | 1.1102E+00 | -9.8384E-01 | 0 |
| 6 | 1.9105 | -2.2922E-01 | 2.9793E-01 | 1.2007E-01 | -5.6197E-01 | -1.2634E+00 | 3.319E+00 | -2.4223E+00 |
| 7 | -0.50743 | 7.4315E-01 | -1.6136E-01 | 1.6106E-01 | 3.7553E-01 | -2.5947E-01 | 2.0093E-01 | 3.085E-02 |
| 8 | -2.1012 | 7.4176E-01 | -8.7614E-01 | 7.9648E-01 | -6.2158E-01 | 2.1502E-01 | 1.829E-01 | -1.995E-01 |
| 9 | -1.7534 | 3.838E-01 | -2.7668E-01 | 1.8707E-01 | 4.5549E-02 | -8.4058E-02 | -4.6003E-02 | 3.5297E-02 |
| 10 | -1.9629 | -3.861E-02 | 1.0374E-01 | -8.8898E-02 | 4.641E-02 | 2.3549E-02 | -3.0954E-02 | 7.5269E-03 |
| 11 | -1 | -6.1734E-02 | 4.334E-02 | -3.7275E-02 | 1.4132E-02 | -1.5749E-03 | -5.6401E-04 | 1.4881E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.18 | mm | 0.0127 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.21 | mm | 0.0497 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.66 | mm | 0.0133 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.08 | mm | 0.0406 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.28 | mm | 0.0182 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
