# Miniature camera lens, 3 elements, 3.71 mm, f/2.5

- lens: US10031317B2/embodiment-5
- source: US10031317B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.5
- half_field_deg: 18.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 3.71 mm at
f/2.5, with a half field of 18.6 degrees.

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
- Half field: 18.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop |
| 2 | 1.045 | 0.527 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.397 | 0.08 | air | asphere |
| 4 | -10.94 | 0.765 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.54 | 0.468 | air | asphere |
| 6 | -1.778 | 0.905 | 1.583 / 30.2 | element 3, asphere |
| 7 | -2.384 | 0.2 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.571 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.86676 | 4.9625E-02 | 2.942E-01 | -9.5789E-01 | 1.7697E+00 | -1.1649E+00 | 0 |
| 3 | -9.2674 | 9.1615E-02 | -1.0048E-02 | -2.7309E-01 | 8.443E-01 | -9.4767E-01 | 0 |
| 4 | 90 | 8.4067E-02 | 3.1589E-02 | -4.1253E-01 | 1.0444E+00 | -1.1491E+00 | 0 |
| 5 | -90 | 2.5904E+00 | -2.1869E+01 | 1.4757E+02 | -5.8822E+02 | 1.2667E+03 | -1.0836E+03 |
| 6 | 5.0852 | -1.8619E-01 | -6.6358E-01 | 3.8243E+00 | -1.1742E+01 | 5.1203E+00 | 2.6862E+01 |
| 7 | -0.057943 | -5.6141E-02 | -3.8961E-01 | 1.0387E+00 | -1.5453E+00 | 1.1266E+00 | -3.269E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.06 | mm | 0.0165 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.58 | mm | 0.213 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
