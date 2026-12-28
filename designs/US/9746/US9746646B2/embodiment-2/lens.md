# Miniature camera lens, 6 elements, 3.906 mm, f/2.05

- lens: US9746646B2/embodiment-2
- source: US9746646B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.906
- f_number: 2.05
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.906 mm at f/2.05, with a half field
of 41.3 degrees.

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
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop in the patent, stop |
| 2 | 1.51908 | 0.6 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 14.33117 | 0.059 | air | 2 in the patent, asphere |
| 4 | 34.1888 | 0.24 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.4789 | 0.377 | air | 4 in the patent, asphere |
| 6 | -61.3813 | 0.242 | 1.6397 / 23.53 | 5 in the patent, element 3, asphere |
| 7 | -96.57146 | 0.078 | air | 6 in the patent, asphere |
| 8 | 4.91934 | 0.372 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | 5.17762 | 0.373 | air | 8 in the patent, asphere |
| 10 | -7.49478 | 0.512 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.31517 | 0.506 | air | 10 in the patent, asphere |
| 12 | -2.877 | 0.414 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 2.41807 | 0.52 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.179 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.40088 | -3.6777E-03 | 2.8909E-02 | -2.1526E-02 | -9.0835E-03 | 1.5311E-02 | 1.3637E-02 | -2.567E-02 |
| 3 | 0 | -3.777E-02 | 1.0818E-02 | 3.5228E-02 | -3.8826E-02 | -5.6957E-02 | 3.2369E-03 | 3.6712E-02 |
| 4 | 16.578 | -8.8559E-03 | 3.1152E-02 | 2.1504E-02 | 1.9774E-04 | -4.2649E-02 | -7.0497E-02 | 9.3977E-02 |
| 5 | -2.4633 | 2.7059E-02 | 2.1201E-02 | 9.8279E-02 | 3.1597E-02 | -1.0982E-01 | -1.3285E-01 | 1.9187E-01 |
| 6 | -7669.6 | -2.0749E-02 | -6.0434E-02 | -2.9271E-02 | 3.2567E-02 | 4.9881E-02 | 2.4601E-02 | -4.7741E-02 |
| 7 | 5029.1 | -2.6963E-02 | -7.2019E-02 | 4.928E-03 | 3.6069E-02 | 2.13E-02 | -1.8706E-04 | -1.1035E-02 |
| 8 | 0 | -1.3337E-01 | 1.0544E-02 | 1.0671E-02 | 5.8292E-03 | 2.301E-03 | -4.5915E-04 | -1.2376E-03 |
| 9 | 0 | -1.0851E-01 | 1.2129E-02 | 4.7722E-03 | -1.7231E-03 | -8.805E-04 | 7.1875E-05 | 1.4344E-04 |
| 10 | 7.7607 | -1.8893E-02 | -1.2732E-02 | 1.9952E-03 | -1.7485E-03 | 9.3804E-05 | 1.917E-04 | 1.0511E-05 |
| 11 | -3.7863 | -3.5794E-02 | 1.7648E-02 | -1.1418E-03 | -6.7872E-05 | -7.6966E-05 | -4.3165E-06 | 2.9216E-06 |
| 12 | 0 | -9.3462E-05 | 4.019E-03 | 5.7923E-05 | -2.8853E-05 | -2.0041E-06 | 6.2658E-08 | 5.0407E-08 |
| 13 | -20.452 | -2.7121E-02 | 4.0868E-03 | -7.5667E-04 | 3.2432E-05 | 1.5889E-06 | 6.4978E-08 | 2.698E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.906 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.072 | mm | 0.0246 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.025 | mm | 0.0482 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -264.018 | mm | 2.11 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 120.227 | mm | 0.962 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.897 | mm | 0.0232 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.3 deg | 3.475 | mm | 0.0695 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
