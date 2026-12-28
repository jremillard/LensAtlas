# Miniature camera lens, 5 elements, 5.99 mm, f/2.8

- lens: US9864165B2/embodiment-6
- source: US9864165B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.99 mm at f/2.8, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.483 | air | stop |
| 2 | 1.377 | 0.716 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.321 | 0.2 | air | asphere |
| 4 | 9.425 | 0.36 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.661 | 0.405 | air | asphere |
| 6 | 3.074 | 0.39 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.222 | 0.322 | air | asphere |
| 8 | -13.629 | 0.424 | 1.65 / 21.4 | element 4, asphere |
| 9 | -15.109 | 0.633 | air | asphere |
| 10 | -2.673 | 1 | 1.65 / 21.4 | element 5, asphere |
| 11 | -3.99 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.589 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.2117 | 1.4312E-01 | -5.6992E-02 | 7.7259E-02 | -7.3333E-02 | 4.058E-02 | -7.6642E-03 |
| 3 | 19.927 | -1.1009E-01 | 2.6849E-01 | -4.2289E-01 | 4.2527E-01 | -2.2932E-01 | 4.967E-02 |
| 4 | 77.586 | -1.4375E-01 | 5.1115E-01 | -8.485E-01 | 9.481E-01 | -6.0561E-01 | 1.5162E-01 |
| 5 | 7.3259 | -7.4318E-02 | 3.2404E-01 | -2.0996E-01 | 1.7549E-01 | -1.6513E-01 | 1.6158E-01 |
| 6 | -38.573 | -4.4185E-02 | 1.3068E-02 | 1.6035E-01 | -1.1342E-01 | 1.9941E-02 | 0 |
| 7 | -9.1776 | -1.1625E-01 | 3.5027E-02 | 7.746E-02 | 1.2882E-02 | -4.8393E-02 | 0 |
| 8 | 90 | -7.0481E-02 | -2.1485E-01 | 2.5489E-01 | -4.4808E-02 | -7.1269E-02 | 2.2712E-02 |
| 9 | 90 | 3.4386E-03 | -1.2301E-01 | 1.9832E-01 | -1.2119E-01 | 3.3164E-02 | -2.4835E-03 |
| 10 | 2.2088 | -6.6382E-02 | 3.0921E-02 | -1.2877E-02 | 9.551E-03 | -3.6212E-03 | 1.4846E-03 |
| 11 | 1.5287 | -8.4166E-02 | 2.9545E-02 | -1.1419E-02 | 2.9094E-03 | -5.4096E-04 | 4.1684E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.83 | mm | 0.0466 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.58 | mm | 0.141 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -241.45 | mm | 1.93 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.78 | mm | 0.142 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
