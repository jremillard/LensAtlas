# Miniature camera lens, 5 elements, 2.965 mm, f/1.6

- lens: US9933599B2/embodiment-5
- source: US9933599B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.965
- f_number: 1.6
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.965 mm at
f/1.6, with a half field of 44 degrees.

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
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.019307 | air | stop |
| 2 | 2.32518 | 0.391589 | 1.565 / 58 | element 1, asphere |
| 3 | 6.2087 | 0.356032 | air | asphere |
| 4 | 2.30554 | 0.2 | 1.64 / 23.8 | element 2, asphere |
| 5 | 2.00575 | 0.137045 | air | asphere |
| 6 | 2.25476 | 0.2 | 1.64 / 23.8 | element 3, asphere |
| 7 | 2.79286 | 0.226114 | air | asphere |
| 8 | -1.81072 | 0.829463 | 1.565 / 58 | element 4, asphere |
| 9 | -0.9229 | 0.05 | air | asphere |
| 10 | 0.96176 | 0.306547 | 1.64 / 23.8 | element 5, asphere |
| 11 | 0.62698 | 1 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.533901 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 3.63052 | -7.99869E-02 | -9.08808E-03 | -1.63867E-01 | 1.76316E-01 | -1.32913E-01 | -1.64504E-04 |
| 3 | -12.293494 | -9.05202E-02 | -3.40233E-02 | -7.21529E-02 | 5.72237E-02 | -2.63241E-02 | 1.36678E-04 |
| 4 | -24.094771 | 9.78941E-02 | -2.89132E-01 | 1.55063E-01 | -2.56871E-01 | 1.4562E-01 | -5.36682E-05 |
| 5 | -17.675801 | 5.46104E-02 | -1.01862E-01 | -6.49375E-02 | -1.67143E-02 | 3.22926E-03 | 1.59164E-02 |
| 6 | -30.329465 | -3.21792E-02 | -3.27792E-01 | 1.09665E-01 | 3.06568E-01 | -3.08904E-01 | 9.34031E-02 |
| 7 | -0.279206 | -1.283E-01 | -3.98238E-02 | -3.40218E-02 | 1.85097E-01 | -1.32945E-01 | 3.00399E-02 |
| 8 | -20.319197 | -1.06418E-01 | 2.42999E-01 | -1.63965E-02 | -1.83401E-01 | 1.28372E-01 | -2.7057E-02 |
| 9 | -2.878216 | -8.44667E-02 | 1.4315E-02 | 1.91965E-03 | 6.59564E-03 | 3.68701E-03 | -1.98523E-03 |
| 10 | -5.265559 | -5.09866E-02 | -1.34701E-02 | 4.43731E-03 | 6.20683E-04 | -8.28726E-04 | 1.46033E-04 |
| 11 | -3.700792 | -6.93837E-02 | 1.0088E-02 | -1.43012E-03 | 5.3905E-06 | 4.36688E-06 | -2.92084E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96542 | mm | 0.0119 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.32788 | mm | 0.0506 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.3948 | mm | 0.259 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.8405 | mm | 0.127 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.48209 | mm | 0.0199 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.35742 | mm | 0.0349 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 15.9692): patent's element focal length is at the 555
  nm reference; the printed index 1.64 is the d-line value.
