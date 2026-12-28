# Miniature camera lens, 5 elements, 3.6 mm, f/2.5

- lens: US8786962B2/embodiment-5
- source: US8786962B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.5
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing system". It has
5 elements and 10 aspheric surfaces. The focal length is 3.6 mm at f/2.5, with a half field of 37.9
degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.095 | air | stop |
| 2 | 1.9215 | 0.479 | 1.566 / 61.1 | element 1, asphere |
| 3 | -87.7193 | 0.224 | air | asphere |
| 4 | -94.3396 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.2541 | 0.168 | air | asphere |
| 6 | 6.4926 | 0.326 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.9013 | 0.417 | air | asphere |
| 8 | -0.84169 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.02266 | 0.122 | air | asphere |
| 10 | 2.22717 | 1.044 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.47932 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.49453 | -3.64775E-02 | -4.26996E-03 | -1.98389E-01 | 1.99116E-01 | -1.68728E-01 | 1.00149E-02 | 0 |
| 3 | -90 | -1.66807E-01 | 3.06798E-02 | -1.07392E-01 | 6.70951E-02 | 2.1749E-02 | -1.34464E-02 | 0 |
| 4 | -90 | -2.61255E-01 | 4.46777E-01 | -3.70153E-01 | 2.61124E-01 | 4.32571E-03 | -5.59788E-02 | 0 |
| 5 | -90 | -1.78683E-01 | 3.03241E-01 | -1.83601E-01 | 5.53974E-02 | 4.87838E-04 | 5.49606E-03 | 0 |
| 6 | -90 | -1.77119E-01 | -8.88095E-02 | 2.06959E-01 | 4.67993E-02 | -2.2755E-01 | 3.04753E-01 | -1.60392E-01 |
| 7 | 0.430356 | -4.88543E-02 | -1.46444E-01 | 1.29787E-01 | 5.6983E-02 | -2.01859E-02 | -1.98795E-03 | 0 |
| 8 | -2.88181 | 1.17057E-01 | -4.16211E-01 | 4.52866E-01 | -1.78554E-01 | -1.84328E-02 | 4.96184E-03 | -4.12597E-03 |
| 9 | -0.705426 | 2.04396E-01 | -1.22353E-01 | 4.248E-02 | 5.56085E-02 | -2.2038E-02 | -2.47299E-02 | 1.38065E-02 |
| 10 | -24.6169 | -1.46016E-01 | 4.54654E-02 | -1.56447E-02 | 2.74964E-03 | 8.66152E-04 | -5.56226E-05 | -5.24432E-05 |
| 11 | -8.11184 | -5.82103E-02 | 1.93389E-02 | -6.54035E-03 | 1.34373E-03 | -1.53336E-04 | 7.16877E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.26 | mm | 0.0501 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.18 | mm | 0.0414 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.76 | mm | 0.15 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.94 | mm | 0.128 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
