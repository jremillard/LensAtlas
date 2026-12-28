# Miniature camera lens, 5 elements, 3.71 mm, f/2

- lens: US9001435B2/embodiment-8
- source: US9001435B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.71 mm at f/2, with a half
field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.351 | air | stop |
| 2 | 1.352 | 0.708 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.394 | 0.072 | air | asphere |
| 4 | -13.062 | 0.232 | 1.639 / 23.5 | element 2, asphere |
| 5 | 6.508 | 0.38 | air | asphere |
| 6 | -72.315 | 0.283 | 1.614 / 25.6 | element 3, asphere |
| 7 | 14.986 | 0.25 | air | asphere |
| 8 | 16.504 | 0.387 | 1.64 / 23.3 | element 4, asphere |
| 9 | 81.301 | 0.179 | air | asphere |
| 10 | 1.983 | 0.75 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.5 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.076268 | -5.4113E-02 | 2.0631E-01 | -4.8142E-01 | 5.6813E-01 | -2.8405E-01 | 6.5859E-03 | 0 |
| 3 | -6.9132 | -1.1709E-02 | -2.5573E-01 | 1.1979E+00 | -2.4216E+00 | 1.9735E+00 | -5.8983E-01 | 0 |
| 4 | 5 | -3.7084E-03 | -1.8187E-02 | 7.8695E-01 | -2.0836E+00 | 1.8263E+00 | -5.1371E-01 | 0 |
| 5 | -3.2253 | 3.1545E-02 | 2.3309E-01 | -1.2676E-01 | -7.9202E-02 | -6.9743E-02 | 2.7078E-01 | 0 |
| 6 | 5 | -2.4381E-01 | 5.2013E-02 | -2.4545E-01 | 3.017E+00 | -8.7135E+00 | 1.0096E+01 | -4.1658E+00 |
| 7 | -29.3 | -2.0379E-01 | -1.54E-02 | -8.0343E-01 | 3.0094E+00 | -4.5802E+00 | 3.3046E+00 | -8.9853E-01 |
| 8 | -1.2737 | 2.8934E-01 | -8.3901E-01 | 8.832E-01 | -6.7009E-01 | 2.6739E-01 | -5.4179E-02 | 1.1803E-02 |
| 9 | 5 | 1.3449E-01 | -2.3056E-01 | 1.3261E-01 | -5.5965E-02 | 1.9921E-02 | -4.375E-03 | 3.7616E-04 |
| 10 | -3.2135 | -3.7007E-01 | 2.5417E-01 | -1.0161E-01 | 2.6057E-02 | -4.1751E-03 | 3.7847E-04 | -1.4742E-05 |
| 11 | -4.9569 | -1.8318E-01 | 1.1009E-01 | -5.4713E-02 | 1.7633E-02 | -3.3634E-03 | 3.4182E-04 | -1.414E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.77 | mm | 0.0542 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.19 | mm | 0.162 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.29 | mm | 0.258 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -25.11 | mm | 0.201 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
