# Miniature camera lens, 5 elements, 3.9 mm, f/2.6

- lens: US8305697B1/embodiment-6
- source: US8305697B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.6
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.9 mm at f/2.6, with a
half field of 35.3 degrees.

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
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02248 | 0.75 | 1.535 / 56.3 | element 1, asphere |
| 2 | -23.6208 | 0.1 | air | asphere |
| 3 | -9.5074 | 0.26 | 1.633 / 23.4 | element 2, asphere |
| 4 | 36.3602 | 0.044 | air | asphere |
| 5 | infinity | 0.546 | air | stop |
| 6 | -4.9878 | 0.494 | 1.614 / 25.6 | element 3, asphere |
| 7 | 24.2136 | 0.178 | air | asphere |
| 8 | -4.4207 | 0.96 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.77383 | 0.355 | air | asphere |
| 10 | -5.0052 | 0.34 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.25577 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.55945 | 1.3109E-01 | -9.5206E-02 | 1.06354E-01 | -9.54904E-02 | 5.26627E-02 | -1.19199E-02 |
| 2 | 1 | -1.146E-03 | 4.49655E-02 | -1.13154E-01 | 1.84275E-01 | -1.46059E-01 | 4.18989E-02 |
| 3 | -68.8817 | -4.91241E-02 | 3.6966E-02 | 8.71813E-02 | -2.98414E-01 | 3.38514E-01 | -1.41964E-01 |
| 4 | -0.0000000000000603961 | -7.57358E-02 | 9.28031E-02 | -2.0973E-01 | 3.88552E-01 | -4.45942E-01 | 2.39117E-01 |
| 6 | -45.1847 | -2.22511E-01 | -7.80825E-02 | 9.95616E-02 | -4.58301E-02 | 3.1961E-02 | 0 |
| 7 | -13.4871 | -1.01306E-01 | -2.79838E-02 | 6.78438E-02 | -3.96558E-02 | 9.11921E-03 | 0 |
| 8 | 9.02764 | -8.60242E-02 | 1.53433E-01 | -1.57659E-01 | 1.32285E-01 | -6.52787E-02 | 1.38703E-02 |
| 9 | -2.70669 | -1.56728E-01 | 1.12182E-01 | -6.63176E-02 | 3.26801E-02 | -1.00033E-02 | 1.64244E-03 |
| 10 | -0.0226054 | 9.80494E-02 | -5.02408E-02 | 1.01908E-02 | -4.5569E-04 | -9.21751E-05 | 8.5953E-06 |
| 11 | -9.54631 | -1.52943E-02 | 4.3796E-03 | -3.57217E-03 | 9.1441E-04 | -9.41347E-05 | 3.30006E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.52 | mm | 0.0282 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.88 | mm | 0.095 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.69 | mm | 0.0535 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.84 | mm | 0.0147 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
