# Miniature camera lens, 6 elements, 4.09 mm, f/2.05

- lens: US9823446B2/embodiment-6
- source: US9823446B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.05
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.09 mm at f/2.05, with a half field
of 38 degrees.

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
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.455 | 0.577 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.02 | 0.028 | air | asphere |
| 4 | infinity | 0.025 | air |  |
| 5 | -19.098 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 6 | 7.04 | 0.399 | air | asphere |
| 7 | 23.261 | 0.313 | 1.64 / 23.3 | element 3, asphere |
| 8 | 21.169 | 0.406 | air | asphere |
| 9 | -1.704 | 0.412 | 1.544 / 55.9 | element 4, asphere |
| 10 | -1.19 | 0.05 | air | asphere |
| 11 | 3.012 | 0.32 | 1.64 / 23.3 | element 5, asphere |
| 12 | 2.363 | 0.401 | air | asphere |
| 13 | 3.534 | 0.38 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.557 | 0.4 | air | asphere |
| 15 | infinity | 0.175 | 1.517 / 64.2 |  |
| 16 | infinity | 0.619 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.21067 | -1.699E-02 | 7.8771E-02 | -2.4746E-01 | 3.3585E-01 | -1.9392E-01 | 0 | 0 |
| 3 | -5.6569 | -7.7776E-02 | -1.2742E-01 | 6.7762E-01 | -1.1106E+00 | 8.0436E-01 | -2.3147E-01 | 0 |
| 5 | -90 | -7.3328E-02 | -2.3323E-02 | 7.5794E-01 | -1.5114E+00 | 1.2892E+00 | -3.8145E-01 | 0 |
| 6 | -25.675 | 5.2741E-04 | 8.7884E-02 | 1.7598E-01 | -4.5486E-01 | 3.5743E-01 | 8.2134E-04 | 0 |
| 7 | -89.994 | -2.366E-01 | 4.5042E-01 | -2.5429E+00 | 6.8301E+00 | -1.0414E+01 | 8.2898E+00 | -2.6002E+00 |
| 8 | -16.435 | -1.4887E-01 | 2.1562E-01 | -8.7785E-01 | 1.6806E+00 | -1.8291E+00 | 1.0625E+00 | -2.3565E-01 |
| 9 | -4.1629 | 3.8475E-03 | 8.923E-02 | -1.0692E-01 | 4.6517E-02 | -6.4329E-03 | 0 | 0 |
| 10 | -1.679 | 2.5395E-02 | -9.5194E-03 | 4.9179E-03 | 5.5155E-02 | -5.4968E-02 | 1.9007E-02 | -2.298E-03 |
| 11 | -7.3615 | -1.0796E-01 | 4.0729E-02 | -3.2408E-02 | 8.2337E-03 | -5.943E-04 | -8.7087E-04 | 5.8567E-05 |
| 12 | -23.154 | -5.8209E-02 | -2.1011E-03 | 9.1179E-03 | -1.0066E-02 | 4.5659E-03 | 2.9787E-04 | -1.3752E-05 |
| 13 | -90 | -2.8589E-01 | 1.6516E-01 | -5.7829E-02 | 1.5191E-02 | -2.7791E-03 | 2.6734E-04 | -1.2035E-05 |
| 14 | -12.489 | -1.6547E-01 | 9.4166E-02 | -4.0983E-02 | 1.2568E-02 | -2.4608E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.01 | mm | 0.0641 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -390.82 | mm | 3.13 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.65 | mm | 0.0452 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.23 | mm | 0.17 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 11, 12,
  13, 14 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
