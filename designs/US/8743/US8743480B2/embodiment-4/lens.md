# Wide-angle lens, 5 elements, 2.18 mm, f/2.5

- lens: US8743480B2/embodiment-4
- source: US8743480B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.5
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.18 mm at f/2.5, with a
half field of 51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.945 | 0.668 | 1.535 / 56.3 | element 1, asphere |
| 2 | -2.203 | 0.334 | air | asphere |
| 3 | -3.476 | 0.452 | 1.535 / 56.3 | element 2, asphere |
| 4 | -3.394 | -0.03 | air | asphere |
| 5 | infinity | 0.134 | air | stop |
| 6 | -25.435 | 1.029 | 1.542 / 62.9 | element 3, asphere |
| 7 | -0.945 | 0.473 | air | asphere |
| 8 | -0.479 | 0.354 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.29 | 0.125 | air | asphere |
| 10 | 0.807 | 0.765 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.758 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.355 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -19.346 | 2.06E-02 | -3.2645E-03 | -2.4002E-05 | 2.2012E-04 | -3.7549E-05 | 2.3479E-06 | 0 |
| 2 | -17.959 | 3.1681E-02 | -1.7428E-02 | 1.0946E-02 | -4.7926E-03 | 1.3734E-03 | -1.5814E-04 | 0 |
| 3 | -8.2402 | 8.9406E-02 | -5.0114E-01 | 9.3591E-01 | -2.7594E-01 | -1.7836E+00 | 1.8773E+00 | 0 |
| 4 | -14.997 | -1.9049E-01 | 9.7634E-02 | -9.7587E-01 | 3.0646E+00 | 2.2421E-01 | -3.1281E-08 | 0 |
| 6 | -20 | -3.2539E-01 | 3.6611E-01 | -3.7937E+00 | 7.5413E+00 | 9.1497E+00 | -2.4867E+01 | 0 |
| 7 | -5.3181 | -6.6446E-01 | 8.2444E-01 | -9.6831E-01 | 5.9231E-01 | -2.8682E-01 | -1.5308E-01 | 0 |
| 8 | -2.9058 | -5.9685E-01 | 1.7556E+00 | -2.1898E+00 | 1.4623E+00 | -4.4871E-01 | 2.325E-02 | 1.4517E-05 |
| 9 | -0.68022 | -1.5012E-01 | 6.7091E-01 | -6.1093E-01 | 3.1131E-01 | -8.8501E-02 | 1.0428E-02 | 9.9903E-06 |
| 10 | -5.9278 | -1.4092E-02 | -4.3548E-02 | 3.0215E-02 | -1.2058E-02 | 2.8174E-03 | -3.2891E-04 | 0 |
| 11 | -0.48272 | -7.636E-02 | -2.4091E-02 | 2.3179E-02 | -9.1572E-03 | 1.9273E-03 | -2.1646E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.45 | mm | 0.0996 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 92.01 | mm | 0.736 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
