# Miniature camera lens, 5 elements, 6.5 mm, f/2.7

- lens: US9823449B1/embodiment-3
- source: US9823449B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.5
- f_number: 2.7
- half_field_deg: 21.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical telephoto imaging lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 6.5 mm at f/2.7, with a half field
of 21.75 degrees.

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
- Half field: 21.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56 | 1.08 | 1.535 / 56 | element 1, asphere |
| 2 | -4.81 | 0.05 | air | asphere |
| 3 | -5.5 | 0.23 | 1.609 / 26 | element 2, asphere |
| 4 | 2.93 | 0.23 | air | asphere |
| 5 | infinity | 0.85 | air | stop |
| 6 | 12.98 | 0.23 | 1.535 / 56 | element 3, asphere |
| 7 | 5.11 | 1.04 | air | asphere |
| 8 | -3.32 | 0.25 | 1.545 / 56 | element 4, asphere |
| 9 | -35.18 | 0.06 | air | asphere |
| 10 | 9.2 | 0.68 | 1.643 / 22 | element 5, asphere |
| 11 | 108 | 0.26 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.48212 | 1.6594E-02 | 5.5809E-03 | 2.5888E-03 | -2.1584E-04 | 4.8463E-04 | 1.475E-04 | 0 |
| 2 | 7.3648 | 8.979E-02 | -4.2933E-02 | 3.2145E-02 | -1.5469E-02 | 3.4699E-03 | 0 | 0 |
| 3 | -5.3209 | 3.8395E-02 | 1.5821E-02 | -1.3972E-02 | 5.0034E-03 | 2.5795E-04 | 0 | 0 |
| 4 | -10 | 4.517E-02 | 4.8673E-02 | 6.4521E-02 | -1.2341E-01 | 1.0435E-01 | 7.3002E-03 | 0 |
| 6 | -39.452 | -1.9681E-01 | 8.6147E-02 | -3.2731E-02 | 4.4601E-02 | 2.5695E-02 | -3.151E-02 | 0 |
| 7 | -21.299 | -1.4614E-01 | 1.0288E-01 | -6.8874E-02 | 1.1407E-01 | -6.6362E-02 | 1.4714E-02 | 0 |
| 8 | 3.081 | 4.2001E-02 | -1.4166E-01 | 9.6919E-02 | -3.4081E-02 | 8.8853E-04 | 2.1188E-03 | 0 |
| 9 | 30.451 | 5.1607E-02 | -1.1152E-01 | 7.1479E-02 | -3.1721E-02 | 7.9845E-03 | -1.0383E-03 | 5.2267E-05 |
| 10 | -30 | -5.14E-02 | 3.2509E-02 | -1.6724E-02 | 3.8515E-03 | -2.9981E-04 | 2.2826E-07 | 0 |
| 11 | -20 | -7.7041E-02 | 2.357E-02 | -3.9972E-03 | -3.2628E-04 | 3.0058E-04 | -5.8486E-05 | 4.6753E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.92 | mm | 0.127 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.75 | mm | 0.054 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.61 | mm | 0.125 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
