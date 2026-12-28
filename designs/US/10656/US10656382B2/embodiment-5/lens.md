# Wide-angle lens, 5 elements, 1.78 mm, f/1.85

- lens: US10656382B2/embodiment-5
- source: US10656382B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.78
- f_number: 1.85
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.78 mm at f/1.85, with a half field of 55 degrees.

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
- Half field: 55.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20 | 0.436 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.515 | 0.442 | air | asphere |
| 3 | infinity | 0.036 | air | stop |
| 4 | 4.857 | 0.789 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.036 | 0.03 | air | asphere |
| 6 | 2.418 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.218 | 0.251 | air | asphere |
| 8 | -5.652 | 1.078 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.664 | 0.035 | air | asphere |
| 10 | 1.529 | 0.352 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.551 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1102 | 2.7778E-01 | -2.0368E-01 | 1.4088E-01 | -4.8469E-02 | 3.3165E-03 | 0 | 0 |
| 2 | -90 | 1.0927E+00 | -1.6538E+00 | 2.8228E+00 | -6.1958E-01 | 0 | 0 | 0 |
| 4 | 1.1779 | 4.4507E-02 | -7.6577E-01 | 2.777E+00 | -6.1336E+00 | 0 | 0 | 0 |
| 5 | -3.0234 | -7.2308E-01 | 2.4402E+00 | -7.2056E+00 | 1.0429E+01 | -6.7177E+00 | 0 | 0 |
| 6 | -89.569 | -4.0134E-01 | 3.0335E-01 | -3.3244E-01 | -3.8858E-01 | 5.7432E-01 | 0 | 0 |
| 7 | -5.4666 | -3.0846E-01 | 4.6713E-01 | -5.3439E-01 | 2.815E-01 | -4.8994E-02 | 0 | 0 |
| 8 | -99.441 | 1.9735E-01 | -2.8233E-01 | 4.6708E-01 | -4.8794E-01 | 2.6776E-01 | -5.8682E-02 | 0 |
| 9 | -1.3945 | 5.7357E-01 | -1.4069E+00 | 2.1245E+00 | -2.0719E+00 | 1.2281E+00 | -3.7017E-01 | 4.0851E-02 |
| 10 | -28.863 | -3.7193E-02 | -3.848E-01 | 5.4272E-01 | -4.4508E-01 | 1.8376E-01 | -3.1319E-02 | 1.3027E-03 |
| 11 | -4.7617 | -1.7404E-01 | 9.104E-02 | -4.0525E-02 | 9.0448E-03 | -1.7042E-04 | -2.8559E-04 | 3.5075E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.00712 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.08 | mm | 0.0326 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.29 | mm | 0.0103 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.57 | mm | 0.0126 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
