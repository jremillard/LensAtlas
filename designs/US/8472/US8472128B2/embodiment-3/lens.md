# Miniature camera lens, 6 elements, 3.09 mm, f/2.6

- lens: US8472128B2/embodiment-3
- source: US8472128B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.09
- f_number: 2.6
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.09 mm at f/2.6, with a
half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.008 | air | stop |
| 2 | 3.5615 | 0.528 | 1.535 / 56.3 | element 1, asphere |
| 3 | -1.78074 | 0.145 | air | asphere |
| 4 | -9.7551 | 0.265 | 1.614 / 25.6 | element 2, asphere |
| 5 | 1.98759 | 0.271 | air | asphere |
| 6 | 4.6725 | 0.451 | 1.543 / 56.5 | element 3, asphere |
| 7 | -50 | 0.184 | air | asphere |
| 8 | -2.67188 | 0.464 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.02621 | 0.12 | air | asphere |
| 10 | -1.66667 | 0.315 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.98493 | 0.1 | air | asphere |
| 12 | 3.4654 | 0.356 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.65396 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.291 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -56.0011 | 5.46385E-02 | -3.90708E-01 | 2.75977E-01 | -3.21164E-01 | -2.33837E-01 | -8.68706E-02 |
| 3 | -7.96121 | -1.40357E-01 | -2.03447E-01 | 1.66079E-02 | 1.90775E-01 | -2.6041E-01 | -6.89493E-02 |
| 4 | -10.8533 | -5.75325E-02 | -1.95696E-01 | 3.54905E-01 | -6.62505E-01 | 1.10309E+00 | -6.40337E-01 |
| 5 | -12.7363 | -3.89238E-02 | -6.77109E-02 | 1.50826E-01 | -3.53117E-01 | 3.61668E-01 | -1.21687E-01 |
| 6 | -20 | -1.45157E-01 | -3.87234E-02 | 2.58615E-01 | -3.08858E-01 | 1.24996E-01 | 0 |
| 7 | -20 | -7.15297E-02 | -1.11829E-01 | 1.01154E-01 | -8.48646E-02 | 3.22418E-02 | 0 |
| 8 | -4.15719 | 7.04374E-02 | 1.51446E-02 | -2.37499E-01 | 2.85284E-01 | -1.74611E-01 | 4.68735E-02 |
| 9 | -1.0302 | 7.78134E-02 | 1.14674E-02 | 1.21265E-02 | 7.77611E-03 | -1.46258E-03 | 0 |
| 10 | -0.826626 | 4.6687E-02 | 2.94266E-02 | 9.03157E-04 | -1.3222E-03 | -6.22409E-05 | 0 |
| 11 | -7.85259 | -1.15143E-02 | 1.08604E-01 | -1.23704E-01 | 6.5306E-02 | -1.74295E-02 | 2.3053E-03 |
| 12 | -1 | -1.31216E-01 | 1.13732E-02 | 8.73584E-03 | -8.79566E-03 | -5.67582E-04 | 1.10697E-03 |
| 13 | -4.38545 | -9.75667E-02 | 3.9909E-02 | -1.39891E-02 | 2.37177E-03 | -2.06385E-04 | 1.27977E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09 | mm | 0.0124 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent leaves cells of the aspheric table empty and the text does not show which. The terms
  stand where the lens is sharp: the blur over the field is then 0.0031 mm, and at least 0.0152 mm
  with every other choice.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
