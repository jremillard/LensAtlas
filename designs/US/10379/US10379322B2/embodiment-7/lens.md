# Miniature camera lens, 5 elements, 9.13 mm, f/2.66

- lens: US10379322B2/embodiment-7
- source: US10379322B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.13
- f_number: 2.66
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.13 mm at f/2.66, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.6 | air |  |
| 2 | infinity | 2.8 | air |  |
| 3 | 2.765 | 0.737 | 1.545 / 56.1 | element 1, asphere |
| 4 | 5.533 | 0.301 | air | asphere |
| 5 | infinity | 0.223 | air | stop |
| 6 | -6.682 | 0.289 | 1.639 / 23.3 | element 2, asphere |
| 7 | 3.093 | 0.247 | air | asphere |
| 8 | infinity | 0.1 | air |  |
| 9 | 2.922 | 0.549 | 1.66 / 20.4 | element 3, asphere |
| 10 | 13.026 | 0.04 | air | asphere |
| 11 | 6.057 | 0.85 | 1.544 / 56 | element 4, asphere |
| 12 | -2.616 | 0.04 | air | asphere |
| 13 | 3.57 | 0.467 | 1.566 / 37.4 | element 5, asphere |
| 14 | 1.411 | 2 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 4.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.58892 | -4.8943E-04 | 3.6283E-03 | -2.9523E-03 | 8.267E-04 | -1.6549E-04 | 0 | 0 |
| 4 | -25.732 | 1.5365E-02 | -1.0973E-03 | 1.0902E-03 | -1.5977E-03 | 2.3214E-04 | 0 | 0 |
| 6 | -67.401 | -1.14E-01 | 1.3924E-01 | -8.2449E-02 | 2.6749E-02 | -4.5572E-03 | 3.1682E-04 | 0 |
| 7 | -8.9403 | -1.2692E-01 | 1.2796E-01 | -5.4216E-02 | 5.7985E-03 | 3.0871E-03 | -1.0464E-03 | 9.3658E-05 |
| 9 | -2.5268 | -4.6173E-02 | -1.8703E-03 | 2.4744E-02 | -1.5414E-02 | 4.3306E-03 | -5.453E-04 | 1.8787E-05 |
| 10 | 23.762 | 3.5418E-02 | -1.1826E-01 | 1.2621E-01 | -6.8407E-02 | 2.0571E-02 | -3.2943E-03 | 2.2051E-04 |
| 11 | -34.858 | 7.6656E-02 | -1.4888E-01 | 1.3983E-01 | -6.7971E-02 | 1.7235E-02 | -2.2976E-03 | 1.3872E-04 |
| 12 | -23.045 | 9.87E-03 | -7.984E-02 | 1.0282E-01 | -6.2976E-02 | 1.9852E-02 | -3.1915E-03 | 2.0965E-04 |
| 13 | -15.149 | 4.2816E-02 | -1.74E-01 | 2.2444E-01 | -1.5587E-01 | 5.9356E-02 | -1.167E-02 | 9.2854E-04 |
| 14 | -6.7755 | 7.4467E-02 | -1.3763E-01 | 1.5017E-01 | -1.0365E-01 | 4.2339E-02 | -9.2608E-03 | 8.3402E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.13 | mm | 0.0365 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.27 | mm | 0.0742 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.59 | mm | 0.0447 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.47 | mm | 0.0358 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
