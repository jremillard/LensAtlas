# Miniature camera lens, 5 elements, 3.75 mm, f/2.2

- lens: US8964308B2/embodiment-1
- source: US8964308B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.75 mm at f/2.2, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.095 | air | stop |
| 2 | 2.676 | 0.978 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.489 | 0.03 | air | asphere |
| 4 | 3.673 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.492 | 0.513 | air | asphere |
| 6 | -8.108 | 0.448 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.49 | 0.274 | air | asphere |
| 8 | -0.78 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.091 | 0.03 | air | asphere |
| 10 | 1.693 | 1.189 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.506 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.282 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.88499 | -2.2371E-02 | -1.636E-02 | -1.6308E-02 | -2.2612E-02 | 6.9756E-02 | -6.004E-02 | 0 |
| 3 | -10.972 | -9.2013E-02 | 8.5053E-02 | -8.6067E-02 | -9.4672E-03 | 2.658E-02 | -7.2912E-03 | 0 |
| 4 | -57.952 | -9.0862E-02 | 1.2694E-01 | 6.0829E-03 | -1.2404E-01 | 4.993E-02 | 4.0711E-03 | 0 |
| 5 | -7.7154 | -1.5577E-02 | 1.0531E-02 | 1.6045E-01 | -2.5789E-01 | 1.6011E-01 | -4.3749E-02 | 0 |
| 6 | -57.732 | -7.8776E-02 | -5.0649E-02 | 1.0507E-02 | 1.4442E-02 | 1.4734E-02 | 6.0069E-02 | -4.7295E-02 |
| 7 | 2.295 | -2.4758E-02 | -3.0977E-02 | 2.2024E-02 | 3.0814E-02 | -3.0867E-03 | -7.1167E-05 | -8.1514E-04 |
| 8 | -4.2357 | -5.9661E-02 | -1.6763E-02 | 1.207E-01 | -4.8537E-02 | -7.4333E-03 | 2.8314E-03 | 8.2295E-04 |
| 9 | -0.73216 | 1.4377E-01 | -4.1937E-02 | 2.1059E-02 | 9.605E-03 | -3.2027E-03 | -2.6044E-03 | 7.8235E-04 |
| 10 | -21.261 | -1.2594E-01 | 6.6312E-02 | -4.1291E-02 | 2.1031E-02 | -5.8885E-03 | 8.2423E-04 | -4.607E-05 |
| 11 | -6.4122 | -4.7792E-02 | 1.9783E-02 | -8.1064E-03 | 2.2573E-03 | -3.9239E-04 | 3.7206E-05 | -1.4456E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.09 | mm | 0.0327 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.42 | mm | 0.0514 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.6 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.12 | mm | 0.161 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
