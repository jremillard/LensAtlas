# Miniature camera lens, 4 elements, 4.03 mm, f/2.3

- lens: US8503112B2/embodiment-8
- source: US8503112B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 2.3
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.03 mm at f/2.3, with a
half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1782 | 0.607 | 1.53 / 55.8 | element 1, asphere |
| 2 | 10.7822 | 0.205 | air | asphere |
| 3 | infinity | 0.415 | air | stop |
| 4 | 8.3333 | 0.365 | 1.53 / 55.8 | element 2, asphere |
| 5 | 2.78686 | 0.366 | air | asphere |
| 6 | 30.3861 | 1.9 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.35813 | 0.07 | air | asphere |
| 8 | 2.16716 | 0.693 | 1.65 / 21.4 | element 4, asphere |
| 9 | 1.03862 | 1.2 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.72089 | 2.81495E-03 | -1.15658E-02 | 1.04845E-02 | -4.48285E-03 | -5.43888E-04 | 0 | 0 |
| 2 | -1 | -4.90901E-03 | -1.13992E-02 | 3.22609E-03 | -5.10952E-03 | 3.66762E-04 | 0 | 0 |
| 4 | -75.6655 | -1.46859E-01 | 3.65701E-02 | -4.17302E-02 | -1.54929E-03 | -3.48922E-03 | 0 | 0 |
| 5 | -6.73479 | -7.33624E-02 | 1.4234E-02 | -4.27448E-03 | -9.74686E-04 | 4.24326E-05 | 0 | 0 |
| 6 | 83 | 3.8179E-02 | -4.32297E-02 | 3.13481E-02 | -1.4952E-02 | 4.25207E-03 | -6.47099E-04 | 4.0568E-05 |
| 7 | -2.66682 | -3.11598E-02 | 1.71945E-03 | -4.3265E-05 | -1.01871E-04 | 2.56405E-05 | 4.07821E-06 | 0 |
| 8 | -8.63869 | -2.61193E-02 | -2.07487E-03 | 4.42023E-04 | -4.54169E-06 | -7.85633E-06 | 1.66307E-06 | -7.41423E-08 |
| 9 | -3.66518 | -2.67245E-02 | 2.00145E-03 | 1.09789E-04 | -7.66139E-05 | 1.24032E-05 | -9.82139E-07 | 3.67763E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.27 | mm | 0.0662 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.09 | mm | 0.0647 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.05 | mm | 0.0324 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
