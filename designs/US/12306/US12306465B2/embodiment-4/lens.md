# Miniature camera lens, 5 elements, 6.26 mm, f/1.3

- lens: US12306465B2/embodiment-4
- source: US12306465B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.3
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
head-mounted device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.26 mm at
f/1.3, with a half field of 25.5 degrees.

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
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.06 | air | stop |
| 2 | 10.8265 | 2.3 | 1.544 / 56 | element 1, asphere |
| 3 | -15.6761 | 1.214 | air | asphere |
| 4 | -2.6556 | 1.627 | 1.686 / 18.4 | element 2, asphere |
| 5 | -4.5463 | 0.08 | air | asphere |
| 6 | 3.3275 | 2.9 | 1.62 / 60.3 | element 3, asphere |
| 7 | 47.8469 | 0.08 | air | asphere |
| 8 | 298.5075 | 1 | 1.66 / 20.4 | element 4, asphere |
| 9 | 12.25 | 0.312 | air | asphere |
| 10 | 3.1942 | 0.5 | 1.669 / 19.5 | element 5, asphere |
| 11 | 2.7217 | 1.674 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.41673 | -3.3582E-03 | -2.39839E-04 | 1.43279E-05 | -4.4321E-06 | 0 | 0 |
| 3 | 15.3968 | -5.75313E-03 | -2.14634E-04 | 1.38322E-05 | -2.18132E-08 | 0 | 0 |
| 4 | -0.642876 | 1.26891E-02 | -1.9284E-03 | 1.88479E-04 | -5.19851E-06 | 0 | 0 |
| 5 | -3.55478 | -5.31819E-04 | -2.98077E-04 | 2.69671E-05 | -6.58759E-07 | 0 | 0 |
| 6 | -0.510679 | -4.09647E-03 | 1.59361E-04 | -1.3886E-05 | 4.86436E-08 | 0 | 0 |
| 7 | -50 | -1.74209E-03 | 7.13284E-05 | -6.34888E-06 | 1.42844E-07 | 0 | 0 |
| 8 | -50 | 2.69797E-03 | -2.14183E-05 | -1.33513E-06 | -3.08932E-08 | -7.37927E-09 | 0 |
| 9 | 6.86372 | 1.02873E-02 | 7.29058E-05 | -4.19581E-06 | -7.47669E-07 | 5.69045E-08 | 0 |
| 10 | -0.32397 | -4.23713E-03 | -7.51821E-04 | 8.95222E-06 | 8.76339E-07 | 9.20046E-08 | 1.00941E-08 |
| 11 | -1.04308 | -3.94995E-03 | -5.37391E-04 | -4.1018E-05 | 1.34328E-05 | -8.84942E-07 | 1.89283E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.14 | mm | 0.0971 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.32 | mm | 0.115 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.62 | mm | 0.045 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.38 | mm | 0.155 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -47.76 | mm | 0.382 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
