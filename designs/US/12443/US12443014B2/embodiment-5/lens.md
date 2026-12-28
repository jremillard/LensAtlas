# Camera lens, 5 elements, 14.25 mm, f/2.87

- lens: US12443014B2/embodiment-5
- source: US12443014B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.25
- f_number: 2.87
- half_field_deg: 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
14.25 mm at f/2.87, with a half field of 13.8 degrees.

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
- Half field: 13.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.645 | air |  |
| 2 | 5.0411 | 1.241 | 1.581 / 40.9 | element 1, asphere |
| 3 | -25.6673 | 0.04 | air | asphere |
| 4 | 14.306 | 0.3 | 1.562 / 44.6 | element 2, asphere |
| 5 | 3.8959 | 0.546 | air | asphere |
| 6 | infinity | -0.042 | air | stop |
| 7 | 9.8686 | 0.65 | 1.544 / 56 | element 3, asphere |
| 8 | -14.5995 | 0.822 | air | asphere |
| 9 | -1.2913 | 0.417 | 1.669 / 19.5 | element 4, asphere |
| 10 | -1.8557 | 0.05 | air | asphere |
| 11 | -178.379 | 0.423 | 1.544 / 56 | element 5, asphere |
| 12 | -10.4857 | -0.45 | air | asphere |
| 13 | infinity | 0.75 | air |  |
| 14 | infinity | 15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.196 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.400905 | -1.20817E-03 | 4.92076E-04 | -2.48768E-04 | 5.43218E-05 | -4.10875E-06 | 0 | 0 |
| 3 | 81.5723 | 1.31148E-02 | -9.83153E-03 | 3.83362E-03 | -7.05548E-04 | 5.89603E-05 | -1.74653E-06 | 0 |
| 4 | 12.8799 | 1.81473E-02 | -2.25697E-02 | 1.00015E-02 | -2.16409E-03 | 2.19478E-04 | -8.13452E-06 | 0 |
| 5 | -0.185422 | 1.35839E-02 | -1.7807E-02 | 7.52383E-03 | -1.63499E-03 | 1.86546E-04 | -3.90004E-05 | 1.12026E-05 |
| 7 | 9.47912 | 1.16287E-02 | -6.07265E-03 | 7.81412E-04 | 1.01608E-04 | -5.64111E-05 | 5.18689E-06 | 0 |
| 8 | -13.9179 | 2.25854E-03 | -7.98194E-04 | -1.28475E-03 | 6.17498E-04 | -9.74195E-05 | 5.82657E-06 | 0 |
| 9 | -3.12975 | -3.56091E-03 | 9.67137E-03 | -6.77525E-03 | 2.91671E-03 | -7.30269E-04 | 9.73265E-05 | -5.21521E-06 |
| 10 | -4.93299 | -2.08634E-02 | 2.3702E-02 | -1.34501E-02 | 5.0029E-03 | -1.16029E-03 | 1.51887E-04 | -8.3505E-06 |
| 11 | -90 | -8.15872E-02 | 2.92082E-02 | -9.29823E-03 | 1.88983E-03 | -1.25848E-04 | -1.18284E-05 | 1.61784E-06 |
| 12 | -18.6543 | -4.67721E-02 | 1.26135E-02 | -2.70052E-03 | 2.20254E-04 | 8.74169E-05 | -2.28606E-05 | 1.55797E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -1.49646E-06 | 7.343E-08 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.25 | mm | 0.057 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.36 | mm | 0.0589 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.63 | mm | 0.077 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.93 | mm | 0.0874 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.02 | mm | 0.0722 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.46 | mm | 0.164 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
