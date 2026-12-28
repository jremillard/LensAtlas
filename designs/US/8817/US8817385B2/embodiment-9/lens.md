# Miniature camera lens, 5 elements, 3.48 mm, f/2.55

- lens: US8817385B2/embodiment-9
- source: US8817385B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.48
- f_number: 2.55
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.48 mm at f/2.55, with a
half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.479 | 0.472 | 1.544 / 55.9 | element 1, asphere |
| 2 | -89.285 | 0.049 | air | asphere |
| 3 | infinity | 0.097 | air | stop |
| 4 | 3.464 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.601 | 0.235 | air | asphere |
| 6 | 75.536 | 0.598 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.916 | 0.1 | air | asphere |
| 8 | -0.677 | 0.288 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.086 | 0.227 | air | asphere |
| 10 | -4.991 | 0.994 | 1.535 / 56.3 | element 5, asphere |
| 11 | 2.439 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.58411 | -5.0848E-02 | 1.1588E-01 | -6.1228E-01 | 1.2597E+00 | -1.3152E+00 | 4.1368E-01 | 0 |
| 2 | -30 | -9.2156E-02 | 1.3583E-01 | 6.5659E-03 | -3.4733E-01 | -1.9133E-01 | 5.8998E-01 | 0 |
| 4 | -1 | -3.0263E-01 | 6.2786E-01 | -8.1639E-01 | 5.7992E-01 | -9.4236E-01 | 6.8643E-01 | 0 |
| 5 | -0.89776 | -2.4433E-01 | 6.6186E-01 | -5.6728E-01 | -9.7282E-03 | 4.5304E-01 | -2.0943E-01 | 0 |
| 6 | -30 | -1.1386E-01 | 5.6414E-02 | 4.7084E-01 | -2.6291E-01 | -1.4649E+00 | 3.1063E+00 | -1.7786E+00 |
| 7 | -0.19757 | 4.7703E-01 | -5.6435E-02 | -9.6119E-02 | 1.0773E-01 | -6.0098E-01 | 1.2384E-01 | 3.5984E-01 |
| 8 | -2.1876 | 5.6215E-01 | -6.5062E-01 | 5.9303E-01 | -8.3119E-01 | 2.8397E-01 | 2.6592E-01 | -4.3133E-01 |
| 9 | -1.2172 | 3.3979E-01 | -3.8666E-01 | 1.7814E-01 | 5.2959E-02 | -9.7971E-02 | -4.977E-02 | 5.3655E-02 |
| 10 | -1.2115 | -3.3789E-01 | 1.0374E-01 | -8.1606E-02 | -5.1949E-02 | 2.7827E-02 | -1.088E-02 | 6.7402E-03 |
| 11 | -12.184 | -1.0711E-01 | 5.252E-02 | -2.559E-02 | 6.7053E-03 | -8.7862E-04 | 2.7541E-05 | 5.3569E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.48 | mm | 0.0139 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.83 | mm | 0.0386 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.93 | mm | 0.0234 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
