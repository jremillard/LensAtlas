# Miniature camera lens, 5 elements, 3.55 mm, f/2.45

- lens: US8786962B2/embodiment-4
- source: US8786962B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.45
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing system". It has
5 elements and 10 aspheric surfaces. The focal length is 3.55 mm at f/2.45, with a half field of
38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.092 | air | stop |
| 2 | 1.94797 | 0.45 | 1.544 / 55.9 | element 1, asphere |
| 3 | -31.25 | 0.181 | air | asphere |
| 4 | 8.9533 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.52476 | 0.128 | air | asphere |
| 6 | 8.4034 | 0.366 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.2038 | 0.408 | air | asphere |
| 8 | -0.78757 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.99416 | 0.17 | air | asphere |
| 10 | 2.0186 | 1.034 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.46629 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.537 | -3.89411E-02 | 1.56745E-02 | -2.58259E-01 | 2.1963E-01 | -1.68723E-01 | 1.00132E-02 | 0 |
| 3 | -90 | -1.7262E-01 | 6.26265E-02 | -1.68041E-01 | 6.09314E-02 | 2.17502E-02 | -1.34458E-02 | 0 |
| 4 | 20 | -3.11479E-01 | 4.58229E-01 | -4.2185E-01 | 1.96084E-01 | 5.00937E-04 | 1.12362E-02 | 0 |
| 5 | -28.7528 | -1.6578E-01 | 2.41629E-01 | -2.32866E-01 | 8.31474E-02 | -1.07609E-02 | -4.24614E-03 | 0 |
| 6 | -90 | -1.47101E-01 | -7.83866E-02 | 2.30262E-01 | 2.8571E-02 | -2.77643E-01 | 3.42937E-01 | -1.60393E-01 |
| 7 | -16.4913 | -3.65469E-02 | -1.20018E-01 | 1.18188E-01 | 3.93477E-02 | -3.36696E-02 | 9.78754E-04 | 0 |
| 8 | -2.8254 | 1.03572E-01 | -4.25124E-01 | 4.54637E-01 | -1.7121E-01 | -3.00278E-02 | -1.02499E-02 | 3.47989E-03 |
| 9 | -0.686047 | 1.95177E-01 | -1.20829E-01 | 4.30592E-02 | 5.73241E-02 | -1.70984E-02 | -1.85179E-02 | 1.20208E-02 |
| 10 | -20.6212 | -1.46016E-01 | 4.54654E-02 | -1.56447E-02 | 2.74964E-03 | 8.66152E-04 | -5.56226E-05 | -5.24432E-05 |
| 11 | -8.00311 | -5.82103E-02 | 1.93389E-02 | -6.54035E-03 | 1.34373E-03 | -1.53336E-04 | 7.16877E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.31 | mm | 0.0345 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.57 | mm | 0.101 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.94 | mm | 0.232 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
