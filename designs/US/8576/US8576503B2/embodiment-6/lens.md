# Miniature camera lens, 4 elements, 3.25 mm, f/2.65

- lens: US8576503B2/embodiment-6
- source: US8576503B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.25
- f_number: 2.65
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.25 mm at f/2.65, with a
half field of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.139 | air | stop |
| 2 | 1.27163 | 0.554 | 1.535 / 56.3 | element 1, asphere |
| 3 | 20 | 0.137 | air | asphere |
| 4 | -16.4828 | 0.386 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.7332 | 0.492 | air | asphere |
| 6 | -1.20576 | 0.45 | 1.543 / 56.5 | element 3, asphere |
| 7 | -3.2018 | 0.05 | air | asphere |
| 8 | 0.90285 | 0.966 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.39905 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.642522 | 3.93817E-02 | 1.47946E-01 | -1.60916E-01 | -2.19531E-01 | 2.39237E-08 | 0 |
| 3 | 50 | 3.81559E-02 | -6.85904E-01 | 1.31517E+00 | -2.51584E+00 | -1.33191E-07 | 0 |
| 4 | -1 | -1.75537E-02 | -9.55982E-01 | 1.74609E+00 | -3.05078E+00 | 5.96448E-08 | 0 |
| 5 | 10.0965 | 9.9888E-02 | -5.90993E-01 | 1.03308E+00 | -1.21029E+00 | 6.8855E-01 | 0 |
| 6 | -16.1448 | -1.0097E-01 | -2.4496E-01 | 2.43533E-01 | 4.69268E-02 | -3.66392E-01 | 0 |
| 7 | 6.50165 | -4.35899E-01 | 5.05802E-01 | -3.02678E-01 | 7.74137E-02 | 2.98614E-02 | 0 |
| 8 | -6.50611 | -2.21652E-01 | 1.36078E-01 | -3.66538E-02 | 3.96467E-03 | 1.72251E-04 | -5.58902E-05 |
| 9 | -2.07285 | -1.86338E-01 | 8.34935E-02 | -2.73468E-02 | 5.26591E-03 | -4.33521E-04 | 4.77098E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.87 | mm | 0.031 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
