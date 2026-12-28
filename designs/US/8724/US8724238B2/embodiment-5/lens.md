# Miniature camera lens, 5 elements, 3.13 mm, f/2.45

- lens: US8724238B2/embodiment-5
- source: US8724238B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.45
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.13 mm at f/2.45, with a
half field of 34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.203 | 0.395 | 1.569 / 71.3 | element 1, asphere |
| 3 | 3.74 | 0.263 | air | asphere |
| 4 | -100 | 0.24 | 1.607 / 26.6 | element 2, asphere |
| 5 | 3.76 | 0.1 | air | asphere |
| 6 | -2.104 | 0.377 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.792 | 0.242 | air | asphere |
| 8 | -0.703 | 0.26 | 1.607 / 26.6 | element 4, asphere |
| 9 | -0.817 | 0.558 | air | asphere |
| 10 | -1.461 | 0.24 | 1.535 / 56.3 | element 5, asphere |
| 11 | -39.37 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.32607 | -1.8375E-02 | 2.546E-02 | -1.9242E-01 | 5.6216E-01 | -8.711E-01 | -1.1014E+00 | 0 |
| 3 | -21.375 | -2.9167E-02 | -2.9084E-01 | 5.1796E-01 | -1.535E+00 | -2.4386E-01 | -1.1547E+00 | 0 |
| 4 | -1 | -6.7811E-01 | 2.509E-01 | -2.1701E+00 | 2.8311E+00 | -1.008E+00 | -1.358E+00 | 0 |
| 5 | 0 | -3.9572E-01 | 1.1093E-01 | -1.2763E-01 | 2.0315E-01 | -1.7787E-01 | -1.0607E-01 | 0 |
| 6 | -8.8005 | -4.7257E-02 | 4.2659E-01 | 3.9344E-01 | -5.1842E-01 | -1.404E+00 | 2.9225E+00 | -1.9482E+00 |
| 7 | -0.40489 | 4.571E-01 | 3.1558E-02 | 3.6293E-01 | 3.8193E-01 | -5.2963E-01 | 3.0662E-01 | 1.539E-01 |
| 8 | -1.8455 | 4.2589E-01 | -3.4861E-01 | 3.1795E-01 | -7.3914E-01 | 7.7931E-01 | -4.2524E-01 | -4.9214E-01 |
| 9 | -1.1259 | 3.2238E-01 | -1.3467E-01 | 1.7744E-01 | 2.2741E-02 | -1.9066E-01 | -1.2328E-01 | 1.4494E-01 |
| 10 | -6.2483 | -1.302E-01 | 1.0374E-01 | -1.3507E-01 | 9.2831E-02 | 4.5826E-03 | -3.0896E-02 | 9.149E-03 |
| 11 | -1 | -4.5604E-02 | -1.9916E-02 | -4.3357E-03 | 7.6969E-03 | -1.9565E-03 | -5.5904E-04 | 1.8818E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -61.17 | mm | 0.489 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.85 | mm | 0.0228 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -59.9166): very weak meniscus element, rounded radii
  and thickness cannot give -61.17 better (table -59.9).
