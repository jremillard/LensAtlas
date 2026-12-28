# Camera lens, 6 elements, 11.79 mm, f/1.88

- lens: US12669682B2/embodiment-4
- source: US12669682B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.79
- f_number: 1.88
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 11.79 mm at f/1.88, with a half field of 23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.598 | air | stop |
| 2 | 3.8055 | 1.984 | 1.526 / 70.4 | element 1, asphere |
| 3 | 33.9274 | 0.051 | air | asphere |
| 4 | 4.5788 | 0.509 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.4732 | 0.662 | air | asphere |
| 6 | 5.3182 | 0.702 | 1.566 / 37.4 | element 3, asphere |
| 7 | 6.1877 | 0.212 | air | asphere |
| 8 | infinity | 0.416 | air |  |
| 9 | 13.3333 | 0.694 | 1.562 / 44.6 | element 4, asphere |
| 10 | -30.7059 | -0.509 | air | asphere |
| 11 | infinity | 1.26 | air |  |
| 12 | -1.5426 | 0.437 | 1.534 / 56 | element 5, asphere |
| 13 | -2.0154 | -0.31 | air | asphere |
| 14 | infinity | 0.37 | air |  |
| 15 | 4.1915 | 0.672 | 1.544 / 56 | element 6, asphere |
| 16 | 5.2841 | 4.612 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.667 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.214085 | 3.54980106E-04 | 3.33825511E-04 | -2.09201886E-04 | 8.27257492E-05 | -2.04098395E-05 | 3.27756838E-06 | -3.34954539E-07 |
| 3 | 98.6432 | -7.24269467E-03 | 2.0067749E-02 | -2.05174201E-02 | 1.28575883E-02 | -5.42383181E-03 | 1.5934441E-03 | -3.30319078E-04 |
| 4 | -0.432863 | -2.75003495E-02 | 2.55879086E-02 | -2.41391933E-02 | 1.57415221E-02 | -7.09115851E-03 | 2.24294852E-03 | -5.03692492E-04 |
| 5 | -0.241004 | -2.89833486E-02 | 5.40212147E-03 | -1.82841935E-04 | -1.70864002E-03 | 1.49764532E-03 | -7.0662049E-04 | 2.01239362E-04 |
| 6 | -0.167321 | -9.94212543E-03 | 1.22555649E-03 | -2.44818966E-03 | 2.73787956E-03 | -1.55421707E-03 | 5.54663022E-04 | -1.38330639E-04 |
| 7 | -11.0326 | -4.76885434E-03 | -1.19982638E-02 | 1.31547146E-02 | -9.44008478E-03 | 4.83319505E-03 | -1.68294319E-03 | 3.78164361E-04 |
| 9 | -4.82603 | -1.29574695E-02 | -2.88585838E-03 | -2.75023371E-03 | 3.31756891E-03 | -1.22520309E-03 | 1.49432698E-04 | 1.6761593E-05 |
| 10 | -7.72496 | -1.60006023E-02 | 9.42971398E-03 | -2.68738459E-02 | 3.0489129E-02 | -2.05277786E-02 | 9.25275494E-03 | -2.88439775E-03 |
| 12 | -0.998044 | 1.09982393E-01 | -1.62799992E-01 | 1.62139905E-01 | -1.07530261E-01 | 5.31257916E-02 | -2.06517882E-02 | 6.21847995E-03 |
| 13 | -1.03616 | 6.50380214E-02 | -1.28159766E-01 | 1.44452276E-01 | -9.56870695E-02 | 4.32681689E-02 | -1.43168097E-02 | 3.5211055E-03 |
| 15 | 0.0284637 | -6.36813542E-02 | -1.16106055E-02 | 4.398769E-02 | -3.53804377E-02 | 1.64109322E-02 | -5.07596315E-03 | 1.09247041E-03 |
| 16 | -0.246509 | -5.10671606E-02 | 2.31214049E-02 | -1.39587725E-02 | 8.13914902E-03 | -3.58597191E-03 | 1.09565281E-03 | -2.3032549E-04 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | 2.00590525E-08 | -5.63764128E-10 | 2.19122134E-12 | 0 | 0 |
| 3 | 4.81473209E-05 | -4.82707547E-06 | 3.16715202E-07 | -1.22351658E-08 | 2.10841666E-10 |
| 4 | 8.00909625E-05 | -8.82408913E-06 | 6.40729363E-07 | -2.75635969E-08 | 5.31710969E-10 |
| 5 | -3.51919861E-05 | 3.6601108E-06 | -2.03467206E-07 | 4.46184749E-09 | 0 |
| 6 | 2.4151574E-05 | -2.76007455E-06 | 1.83038534E-07 | -5.31708613E-09 | 0 |
| 7 | -5.19138834E-05 | 3.93849807E-06 | -1.25992989E-07 | 0 | 0 |
| 9 | -6.09512268E-06 | 4.45887369E-07 | 0 | 0 | 0 |
| 10 | 6.11741674E-04 | -8.36518513E-05 | 6.60826988E-06 | -2.28090196E-07 | 0 |
| 12 | -1.38361112E-03 | 2.16425225E-04 | -2.24412981E-05 | 1.39072841E-06 | -3.92830632E-08 |
| 13 | -6.31289476E-04 | 7.92037481E-05 | -6.5238829E-06 | 3.1465724E-07 | -6.69956483E-09 |
| 15 | -1.64293446E-04 | 1.69071287E-05 | -1.13215355E-06 | 4.43471628E-08 | -7.69353659E-10 |
| 16 | 3.32862016E-05 | -3.25442764E-06 | 2.05853619E-07 | -7.60562851E-09 | 1.24639212E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.79 | mm | 0.0472 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.96 | mm | 0.0637 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.3 | mm | 0.0744 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 51.76 | mm | 0.414 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.64 | mm | 0.133 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.15 | mm | 0.145 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 30.62 | mm | 0.245 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
