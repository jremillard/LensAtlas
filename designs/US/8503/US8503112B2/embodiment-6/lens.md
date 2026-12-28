# Miniature camera lens, 4 elements, 4.15 mm, f/2.3

- lens: US8503112B2/embodiment-6
- source: US8503112B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.15
- f_number: 2.3
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.15 mm at f/2.3, with a
half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop |
| 2 | 3.7013 | 0.625 | 1.535 / 56.3 | element 1, asphere |
| 3 | -127.5138 | 0.802 | air | asphere |
| 4 | -50 | 0.338 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.2993 | 0.141 | air | asphere |
| 6 | -20.438 | 2.6 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.24443 | 0.07 | air | asphere |
| 8 | 1.70706 | 0.627 | 1.633 / 23.4 | element 4, asphere |
| 9 | 0.83235 | 1.3 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.69729 | -3.10426E-03 | -1.13801E-03 | -5.59346E-03 | -3.25973E-04 | -5.4389E-04 | 0 | 0 |
| 3 | 43 | -1.77131E-02 | -2.18669E-02 | 1.42787E-02 | -1.17167E-02 | 3.6676E-04 | 0 | 0 |
| 4 | 43 | -1.14398E-01 | 3.1007E-02 | -3.54368E-02 | 9.27282E-03 | -3.48922E-03 | 0 | 0 |
| 5 | -5.15069 | -5.83971E-02 | 1.54853E-02 | -5.44477E-03 | 7.42262E-04 | 4.24129E-05 | 0 | 0 |
| 6 | 43 | 3.40725E-02 | -4.30621E-02 | 3.23436E-02 | -1.51513E-02 | 4.25721E-03 | -6.44902E-04 | 4.0568E-05 |
| 7 | -2.72266 | -3.02934E-02 | 1.43058E-03 | 2.65565E-05 | -1.09156E-04 | 1.51511E-05 | 4.39018E-07 | 0 |
| 8 | -4.96185 | -1.41509E-02 | -1.45168E-03 | 4.96091E-04 | -1.71084E-05 | -9.81991E-06 | 1.54383E-06 | -7.96244E-08 |
| 9 | -2.83005 | -2.10876E-02 | 2.02945E-03 | 1.24823E-04 | -9.09038E-05 | 1.44428E-05 | -1.05308E-06 | 3.01432E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.15 | mm | 0.0166 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.74 | mm | 0.0539 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.54 | mm | 0.0603 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.37 | mm | 0.019 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
