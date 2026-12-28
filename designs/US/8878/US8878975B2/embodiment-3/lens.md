# Miniature camera lens, 4 elements, 3.55 mm, f/2.7

- lens: US8878975B2/embodiment-3
- source: US8878975B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.7
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.55 mm at f/2.7, with a half field
of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop |
| 2 | 1.24924 | 0.485 | 1.544 / 55.9 | element 1, asphere |
| 3 | 62.1118 | 0.03 | air | asphere |
| 4 | -5.0221 | 0.256 | 1.65 / 21.4 | element 2, asphere |
| 5 | 25.2496 | 0.502 | air | asphere |
| 6 | -2.49626 | 1.014 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.16872 | 0.557 | air | asphere |
| 8 | -2.48977 | 0.32 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.28928 | 0.5 | air | asphere |
| 10 | infinity | 0.11 | 1.517 / 64.2 |  |
| 11 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.571935 | 1.19684E-02 | -7.0519E-02 | 2.06863E-01 | -6.69376E-01 | 0 | 0 | 0 |
| 3 | 1 | -6.6579E-02 | -9.99041E-02 | -4.93791E-02 | -3.30365E-01 | 0 | 0 | 0 |
| 4 | -31.2289 | 1.88362E-01 | 8.29874E-03 | -1.66602E-01 | 1.12477E-01 | 5.46547E-02 | 0 | 0 |
| 5 | 662.391 | 3.47638E-01 | -3.45047E-02 | 2.0132E-01 | 0 | 0 | 0 | 0 |
| 6 | 2.74106 | -2.99671E-02 | 3.26709E-02 | -2.49088E-02 | -2.88412E-01 | 4.31273E-01 | -5.31599E-02 | -3.44417E-01 |
| 7 | -4.10601 | -1.51867E-01 | 1.13243E-01 | -3.42783E-02 | -9.08267E-03 | 9.5152E-03 | -1.17512E-03 | -4.93496E-04 |
| 8 | -2.00904 | -7.22113E-02 | 3.04849E-02 | -1.8333E-03 | -5.23816E-04 | -1.20641E-04 | 4.45191E-05 | -1.52191E-06 |
| 9 | -15.6081 | -7.37793E-02 | 2.9347E-02 | -8.53251E-03 | 1.31579E-03 | -2.91718E-05 | -1.88008E-05 | 1.70109E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.43 | mm | 0.0514 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
