# Miniature camera lens, 5 elements, 3.81 mm, f/2

- lens: US9001435B2/embodiment-1
- source: US9001435B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/2, with a half
field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.362 | air | stop |
| 2 | 1.362 | 0.601 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.006 | 0.04 | air | asphere |
| 4 | -73.637 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.357 | 0.47 | air | asphere |
| 6 | -6.035 | 0.311 | 1.64 / 23.3 | element 3, asphere |
| 7 | -8.304 | 0.408 | air | asphere |
| 8 | -14.628 | 0.367 | 1.64 / 23.3 | element 4, asphere |
| 9 | 100 | 0.1 | air | asphere |
| 10 | 1.763 | 0.869 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.476 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.331 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15498 | -2.9943E-02 | 1.3823E-01 | -4.1295E-01 | 5.6985E-01 | -3.302E-01 | 6.9456E-03 | 0 |
| 3 | 3.8414 | -9.3516E-02 | -1.7113E-01 | 1.2046E+00 | -2.3636E+00 | 1.9706E+00 | -6.1993E-01 | 0 |
| 4 | 5 | -9.97E-02 | 5.4017E-02 | 7.865E-01 | -1.9237E+00 | 1.8275E+00 | -5.7724E-01 | 0 |
| 5 | -30 | 2.3973E-02 | 1.664E-01 | -1.2886E-01 | 7.1522E-02 | -7.9945E-02 | 2.7088E-01 | 0 |
| 6 | 4.5682 | -1.5976E-01 | -2.5885E-01 | -1.1771E-01 | 3.1218E+00 | -8.7094E+00 | 1.0096E+01 | -4.1658E+00 |
| 7 | 28.786 | -1.0718E-01 | -7.585E-02 | -8.3358E-01 | 3.0583E+00 | -4.5438E+00 | 3.2813E+00 | -9.0061E-01 |
| 8 | 5 | 4.0916E-01 | -8.3876E-01 | 8.5933E-01 | -6.3119E-01 | 2.6737E-01 | -5.4182E-02 | 4.0493E-03 |
| 9 | -30 | 1.6502E-01 | -2.3039E-01 | 1.3267E-01 | -5.9643E-02 | 2.0668E-02 | -4.143E-03 | 3.3279E-04 |
| 10 | -3.2529 | -3.7273E-01 | 2.541E-01 | -1.0153E-01 | 2.6075E-02 | -4.1756E-03 | 3.7732E-04 | -1.4672E-05 |
| 11 | -4.0097 | -1.8274E-01 | 1.1131E-01 | -5.4596E-02 | 1.7569E-02 | -3.3631E-03 | 3.4213E-04 | -1.4138E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.8 | mm | 0.0624 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -36.47 | mm | 0.292 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.92 | mm | 0.159 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 250.47 | mm | 2 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
