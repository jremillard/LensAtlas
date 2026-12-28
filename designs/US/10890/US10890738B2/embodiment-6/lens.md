# Miniature camera lens, 5 elements, 7.48 mm, f/2.65

- lens: US10890738B2/embodiment-6
- source: US10890738B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: 2.65
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 7.48 mm at f/2.65, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.706 | air | stop |
| 2 | 1.73 | 0.959 | 1.545 / 56 | element 1, asphere |
| 3 | 11.226 | 0.03 | air | asphere |
| 4 | 11.406 | 0.235 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.966 | 0.373 | air | asphere |
| 6 | infinity | 0.289 | air |  |
| 7 | -17.499 | 0.401 | 1.584 / 28.2 | element 3, asphere |
| 8 | 13.718 | 1.295 | air | asphere |
| 9 | -6.2 | 0.488 | 1.66 / 20.4 | element 4, asphere |
| 10 | -3.485 | 0.167 | air | asphere |
| 11 | -5.043 | 0.33 | 1.544 / 56 | element 5, asphere |
| 12 | 17.36 | 0.8 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 1.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.18946 | 2.7122E-03 | 5.7601E-03 | -5.3947E-03 | 3.5918E-03 | -9.2467E-04 | 0 | 0 |
| 3 | 0 | 1.5534E-03 | 1.7047E-02 | -7.434E-03 | -2.1727E-03 | 1.0657E-03 | 0 | 0 |
| 4 | 0 | 4.4102E-02 | 1.3459E-02 | 1.9672E-03 | -3.4541E-03 | 8.21E-04 | 0 | 0 |
| 5 | -6.5507 | 9.2054E-02 | -3.6892E-03 | 6.958E-02 | -5.8779E-02 | 3.6689E-02 | 0 | 0 |
| 7 | 0 | 3.8356E-02 | 2.4988E-02 | -3.9133E-02 | 6.3302E-02 | -3.8393E-02 | 8.8091E-03 | 0 |
| 8 | 77.913 | 4.9798E-02 | 1.4811E-02 | -1.2797E-02 | 2.3884E-02 | -1.106E-02 | 1.7973E-03 | 0 |
| 9 | 0 | 1.4631E-02 | -6.3985E-02 | 6.1533E-02 | -3.8073E-02 | 1.1131E-02 | -1.1329E-03 | 0 |
| 10 | -3.0071 | 4.6956E-02 | -1.1549E-01 | 9.7429E-02 | -4.7672E-02 | 1.2657E-02 | -1.6561E-03 | 8.6087E-05 |
| 11 | 0 | -5.1463E-02 | -5.0542E-02 | 6.348E-02 | -2.8828E-02 | 6.627E-03 | -7.3598E-04 | 3.0125E-05 |
| 12 | 0 | -1.0223E-01 | 4.0873E-02 | -1.2739E-02 | 2.9808E-03 | -4.8214E-04 | 3.5411E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.0299 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.33 | mm | 0.0746 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.1 | mm | 0.105 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.26 | mm | 0.0901 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
