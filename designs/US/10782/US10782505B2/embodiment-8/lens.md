# Miniature camera lens, 6 elements, 8.26 mm, f/2.17

- lens: US10782505B2/embodiment-8
- source: US10782505B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.26
- f_number: 2.17
- half_field_deg: 20.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 8.26 mm at f/2.17, with a half field of 20.2 degrees.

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
- Half field: 20.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.804 | air | stop |
| 2 | 2.558 | 0.872 | 1.535 / 56.3 | element 1, asphere |
| 3 | 8.451 | 0.06 | air | asphere |
| 4 | 5.859 | 0.631 | 1.545 / 56 | element 2, asphere |
| 5 | -73.356 | 0.425 | air | asphere |
| 6 | 65.636 | 0.23 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.548 | 0.551 | air | asphere |
| 8 | 9.955 | 0.436 | 1.566 / 37.4 | element 4, asphere |
| 9 | 8.723 | 1.456 | air | asphere |
| 10 | -14.791 | 0.988 | 1.656 / 21.3 | element 5, asphere |
| 11 | -4.023 | 0.192 | air | asphere |
| 12 | -15.241 | 0.522 | 1.535 / 56.3 | element 6, asphere |
| 13 | 3.986 | 0.386 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 1.166 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.35419 | 4.2367E-04 | 9.2354E-04 | -5.0282E-04 | 2.0118E-04 | -2.9038E-05 | 0 | 0 |
| 3 | -0.59585 | -1.1273E-02 | 7.3235E-03 | -8.249E-05 | -8.0372E-04 | 1.2986E-04 | 0 | 0 |
| 4 | 0.31116 | -1.0883E-02 | 4.8797E-03 | 1.8155E-03 | -1.3678E-03 | 8.7937E-05 | 2.3817E-05 | 0 |
| 5 | -89.128 | -3.0201E-03 | -1.3205E-03 | 5.399E-03 | -3.241E-03 | 6.8219E-04 | -4.3841E-05 | 0 |
| 6 | -61.72 | -6.2709E-02 | 9.0262E-02 | -4.6184E-02 | 1.1581E-02 | -1.3712E-03 | 6.0065E-05 | 0 |
| 7 | -24.707 | -8.0177E-03 | 5.8143E-02 | -1.3428E-02 | -1.6591E-03 | 9.6389E-04 | 0 | 0 |
| 8 | 2.6611 | -3.407E-02 | 2.3703E-02 | 1.3839E-02 | -1.1259E-02 | 2.9994E-03 | -2.9602E-04 | 0 |
| 9 | -24.606 | -3.2438E-03 | 1.0787E-02 | 1.0748E-02 | -7.4668E-03 | 2.0665E-03 | -2.3002E-04 | 0 |
| 10 | -90 | -6.9975E-03 | -4.2729E-03 | 6.4669E-04 | 2.7213E-04 | -1.7226E-04 | 2.4069E-05 | 0 |
| 11 | -1.8355 | 6.7887E-03 | -1.4718E-02 | 6.4135E-03 | -1.7072E-03 | 2.9032E-04 | -4.1662E-05 | 3.7878E-06 |
| 12 | -8.0953 | -7.212E-02 | 1.9075E-02 | -6.6528E-03 | 3.2491E-03 | -1.0511E-03 | 1.6159E-04 | -8.9504E-06 |
| 13 | -26.636 | -4.6404E-02 | 1.148E-02 | -2.0682E-03 | 2.3544E-04 | -2.2507E-05 | 1.8777E-06 | -8.569E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.26 | mm | 0.033 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.53 | mm | 0.0522 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.99 | mm | 0.0799 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.69 | mm | 0.0455 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -142.8 | mm | 1.14 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.13 | mm | 0.065 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.86 | mm | 0.0469 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
