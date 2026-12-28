# Miniature camera lens, 4 elements, 4.47 mm, f/2.1

- lens: US8503112B2/embodiment-1
- source: US8503112B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.47
- f_number: 2.1
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.47 mm at f/2.1, with a
half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.14 | 0.48 | 1.544 / 55.9 | element 1, asphere |
| 2 | 12.7315 | 0.094 | air | asphere |
| 3 | infinity | 0.861 | air | stop |
| 4 | -12.3159 | 0.316 | 1.634 / 23.8 | element 2, asphere |
| 5 | 8.1014 | 0.116 | air | asphere |
| 6 | -12.2633 | 2.569 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.33505 | 0.05 | air | asphere |
| 8 | 1.62257 | 0.567 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.8897 | 1.5 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.581 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.4871E-03 | -9.80627E-03 | 9.3118E-03 | -5.89893E-03 | -5.43886E-04 | 0 | 0 |
| 2 | -1 | -9.98324E-03 | 4.27351E-05 | -7.09857E-03 | -2.0785E-03 | 3.67027E-04 | 0 | 0 |
| 4 | 67.1951 | -1.05208E-01 | 3.36187E-02 | -3.52031E-02 | 9.64841E-03 | -3.55448E-03 | 0 | 0 |
| 5 | -1 | -4.74927E-02 | 9.5319E-03 | -4.08372E-03 | 7.07567E-04 | 4.24536E-05 | 0 | 0 |
| 6 | -27.966 | 4.16296E-02 | -4.74606E-02 | 3.32569E-02 | -1.51015E-02 | 4.23363E-03 | -6.4491E-04 | 4.05683E-05 |
| 7 | -2.70892 | -2.91444E-02 | 1.09821E-03 | 1.57329E-04 | -1.03848E-04 | 8.22774E-06 | 1.06707E-06 | 0 |
| 8 | -4.12036 | -1.63869E-02 | 1.69468E-05 | 3.46749E-04 | -1.47312E-05 | -9.78471E-06 | 1.53664E-06 | -7.28658E-08 |
| 9 | -2.78753 | -2.23027E-02 | 2.59541E-03 | 8.17635E-05 | -8.82992E-05 | 1.3817E-05 | -9.84428E-07 | 2.71978E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.47 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.53 | mm | 0.0602 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
