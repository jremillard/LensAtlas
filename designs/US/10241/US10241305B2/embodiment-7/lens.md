# Miniature camera lens, 6 elements, 3.7 mm, f/1.85

- lens: US10241305B2/embodiment-7
- source: US10241305B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 1.85
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.7 mm at f/1.85, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.364 | air | stop |
| 2 | 1.616 | 0.487 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.827 | 0.304 | air | asphere |
| 4 | 5.314 | 0.253 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.411 | 0.146 | air | asphere |
| 6 | 4.897 | 0.523 | 1.534 / 55.9 | element 3, asphere |
| 7 | -6.265 | 0.114 | air | asphere |
| 8 | 96.887 | 0.393 | 1.66 / 20.4 | element 4, asphere |
| 9 | 5.134 | 0.252 | air | asphere |
| 10 | 6.466 | 0.526 | 1.614 / 26 | element 5, asphere |
| 11 | -1.592 | 0.271 | air | asphere |
| 12 | -5.609 | 0.32 | 1.582 / 30.2 | element 6, asphere |
| 13 | 1.297 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36586 | 1.0506E-02 | 2.2224E-02 | -2.3064E-02 | 4.7275E-02 | -3.5508E-02 | 1.4566E-02 | 0 |
| 3 | -23.565 | -7.7813E-03 | -2.4437E-02 | 1.5366E-01 | -2.6237E-01 | 2.2042E-01 | -7.7465E-02 | 0 |
| 4 | -90 | -2.0407E-01 | 7.0763E-02 | 1.2181E-01 | -2.5017E-01 | 1.9378E-01 | -7.2803E-02 | 0 |
| 5 | -13.515 | -1.8134E-01 | 1.2453E-01 | -1.3328E-01 | 2.5494E-01 | -2.8084E-01 | 1.1369E-01 | 0 |
| 6 | 5.7035 | -6.3066E-02 | 3.5897E-02 | -2.9469E-01 | 5.394E-01 | -4.9292E-01 | 1.6951E-01 | 0 |
| 7 | -69.091 | -1.8824E-01 | 2.8631E-01 | -3.4841E-01 | 1.9079E-01 | -6.6305E-02 | 1.3766E-02 | 0 |
| 8 | -90 | -3.8113E-01 | 5.5418E-01 | -7.2826E-01 | 8.3343E-01 | -7.9509E-01 | 4.7171E-01 | -1.1782E-01 |
| 9 | -14.314 | -3.0915E-01 | 2.1002E-01 | -1.2865E-01 | 8.0242E-02 | -5.7048E-02 | 3.0971E-02 | -6.3166E-03 |
| 10 | -46.405 | 4.217E-02 | -1.7135E-01 | 4.5425E-02 | 4.9972E-02 | -5.8961E-02 | 2.1951E-02 | -2.4439E-03 |
| 11 | -8.5731 | 1.1164E-01 | -1.5067E-01 | 5.3584E-04 | 7.3895E-02 | -4.0189E-02 | 8.6074E-03 | -6.8032E-04 |
| 12 | 3.7892 | -1.5156E-01 | -1.3037E-01 | 1.9731E-01 | -8.7012E-02 | 1.8362E-02 | -1.8883E-03 | 7.4745E-05 |
| 13 | -7.747 | -1.7281E-01 | 9.4225E-02 | -3.2888E-02 | 7.2451E-03 | -1.0318E-03 | 8.3524E-05 | -2.6156E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.93 | mm | 0.0554 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.23 | mm | 0.0418 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.23 | mm | 0.0658 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.78 | mm | 0.0142 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
