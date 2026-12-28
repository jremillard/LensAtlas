# Miniature camera lens, 5 elements, 5.2 mm, f/2.55

- lens: US8576497B2/embodiment-8
- source: US8576497B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.2
- f_number: 2.55
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 8 aspheric surfaces. The focal length is 5.2 mm at f/2.55, with a
half field of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.4988 | 0.6 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.6354 | 1.735 | air | asphere |
| 3 | -10.9456 | 2.538 | 1.544 / 55.9 | element 2, asphere |
| 4 | -4.3791 | -0.33 | air | asphere |
| 5 | infinity | 0.395 | air | stop |
| 6 | 5.6452 | 2.9 | 1.62 / 60.3 | element 3 |
| 7 | -5.6452 | 0.075 | air |  |
| 8 | 9.1765 | 0.35 | 1.634 / 23.8 | element 4, asphere |
| 9 | 2.77649 | 0.349 | air | asphere |
| 10 | -8.1301 | 0.5 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.8709 | 3 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 2.761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.432769 | 4.09442E-03 | -1.31191E-03 | -5.04974E-05 | 6.66588E-06 | 0 | 0 |
| 2 | -0.793326 | 2.49632E-02 | -8.31598E-05 | 5.7054E-04 | -2.00381E-04 | 0 | 0 |
| 3 | 0 | 2.28987E-03 | -4.6477E-04 | 2.26941E-04 | -2.45436E-05 | 0 | 0 |
| 4 | 0.211817 | -1.19943E-03 | 1.30638E-04 | -1.00731E-04 | 1.45915E-05 | 0 | 0 |
| 8 | -98.7128 | -4.24832E-02 | 9.30378E-03 | -6.74998E-04 | 1.45564E-05 | -1.59581E-06 | -4.17424E-07 |
| 9 | -8.26094 | -1.45182E-02 | 2.19009E-03 | 8.32903E-04 | -1.30953E-04 | 0 | 0 |
| 10 | -1 | 3.04593E-02 | 3.42066E-03 | -4.65711E-04 | -1.30412E-05 | 0 | 0 |
| 11 | -13.3772 | -2.46887E-03 | 1.42101E-02 | -1.82695E-03 | 4.31924E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.37 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.81 | mm | 0.0945 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.42 | mm | 0.0514 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.04 | mm | 0.104 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
