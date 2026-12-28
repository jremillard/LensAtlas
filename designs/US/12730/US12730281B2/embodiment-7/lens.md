# Camera lens, 4 elements, 13.59 mm, f/2.55

- lens: US12730281B2/embodiment-7
- source: US12730281B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.59
- f_number: 2.55
- half_field_deg: 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 13.59 mm at f/2.55, with a half field of 16.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.41 | air |  |
| 2 | 8.9986 | 1.141 | 1.806 / 40.7 | element 1, asphere |
| 3 | -7.535 | 0.602 | air | asphere |
| 4 | -6.054 | 0.384 | 1.544 / 56 | element 2, asphere |
| 5 | 14.8172 | 0.002 | air | asphere |
| 6 | infinity | 0.03 | air | stop |
| 7 | 11.4744 | 0.388 | 1.639 / 23.5 | element 3, asphere |
| 8 | 2.7786 | 0.474 | air | asphere |
| 9 | 8.2797 | 0.738 | 1.534 / 56 | element 4, asphere |
| 10 | -6.1824 | 0.013 | air | asphere |
| 11 | infinity | 0.515 | air |  |
| 12 | infinity | 14.24 | 1.545 / 56.1 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.207768 | -1.0252882E-03 | 4.1994592E-04 | -3.05408E-05 | -2.2649943E-05 | 6.7794273E-06 | -7.4171483E-07 | 3.1399375E-08 |
| 3 | 2.51563 | 2.4907168E-03 | 2.6601919E-03 | -1.2668207E-03 | 3.0019906E-04 | -3.9368444E-05 | 2.7516611E-06 | -7.8231074E-08 |
| 4 | -1.92393 | -1.352828E-02 | 1.7548121E-02 | -1.9680518E-02 | 1.355355E-02 | -6.1211195E-03 | 1.9332763E-03 | -4.3330719E-04 |
| 5 | -11.0036 | -6.1750144E-02 | 1.0976264E-01 | -1.4294611E-01 | 1.1271399E-01 | -5.6552362E-02 | 1.8828999E-02 | -4.2252397E-03 |
| 7 | 0 | -1.0510462E-01 | 1.4914892E-01 | -1.404462E-01 | 9.0642414E-02 | -3.9379377E-02 | 1.1372843E-02 | -2.1491047E-03 |
| 8 | -5.09057 | -8.1292164E-02 | 8.2930014E-02 | -4.2455959E-02 | 1.082618E-02 | 4.2514203E-04 | -1.3326084E-03 | 4.5056067E-04 |
| 9 | -7.79833 | -2.65429E-02 | -2.6751516E-03 | 1.8534165E-02 | -1.6407633E-02 | 6.9831336E-03 | -1.0980099E-03 | -2.8499336E-04 |
| 10 | 4.23848 | 3.5269431E-03 | -9.0620052E-03 | 1.3233594E-02 | -1.0740684E-02 | 5.3777769E-03 | -1.6747468E-03 | 3.1517834E-04 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 6.7383652E-05 | -6.875346E-06 | 4.1183637E-07 | -1.0941382E-08 |
| 5 | 6.3228056E-04 | -6.0372866E-05 | 3.3126814E-06 | -7.8946378E-08 |
| 7 | 2.5560898E-04 | -1.7392961E-05 | 5.1678708E-07 | 0 |
| 8 | -7.2283674E-05 | 5.600114E-06 | -1.594528E-07 | 0 |
| 9 | 1.7236738E-04 | -3.4495713E-05 | 3.2188075E-06 | -1.1645454E-07 |
| 10 | -3.2627755E-05 | 1.4240685E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.59 | mm | 0.0544 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.25 | mm | 0.042 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.85 | mm | 0.0628 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.74 | mm | 0.0539 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
