# Camera lens, 4 elements, 10.01 mm, f/2.65

- lens: US10139594B2/embodiment-5
- source: US10139594B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.01
- f_number: 2.65
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 10.01 mm at f/2.65, with a half field of 15.6 degrees.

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
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.322 | air | stop |
| 2 | 4.068 | 2.083 | 1.515 / 56.5 | element 1, asphere |
| 3 | -9.203 | 0.07 | air | asphere |
| 4 | 27.027 | 2.312 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.203 | 0.441 | air | asphere |
| 6 | infinity | 0.55 | air |  |
| 7 | 14.613 | 1.1 | 1.66 / 20.4 | element 3, asphere |
| 8 | 22.104 | 0.267 | air | asphere |
| 9 | -2.144 | 0.491 | 1.544 / 55.9 | element 4, asphere |
| 10 | -2.58 | 1.5 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 1.455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36076 | -4.8605E-03 | 5.4652E-04 | -1.8881E-03 | 1.2782E-03 | -5.0475E-04 | 9.9403E-05 | -7.808E-06 |
| 3 | 16.002 | -2.6441E-03 | -3.2403E-03 | 8.9801E-04 | -1.3509E-04 | 1.7644E-05 | -8.804E-07 | 0 |
| 4 | -90 | 4.8172E-03 | -1.9032E-03 | 6.5221E-04 | -2.3251E-04 | 7.8595E-05 | -9.6523E-06 | 0 |
| 5 | 3.7709 | -4.7071E-04 | 2.356E-03 | -5.9822E-05 | -2.0846E-04 | 1.2164E-04 | 0 | 0 |
| 7 | 42.592 | -4.4567E-02 | 3.8927E-04 | -5.0241E-03 | 2.7218E-03 | -7.8515E-04 | 1.1479E-04 | 0 |
| 8 | 47.501 | -5.5462E-02 | 1.8235E-02 | -6.0498E-03 | 1.1884E-03 | -1.0509E-04 | 3.2857E-06 | 0 |
| 9 | -0.72004 | 7.4794E-03 | 6.2497E-02 | -3.5463E-02 | 1.0205E-02 | -1.6639E-03 | 1.4694E-04 | -5.4724E-06 |
| 10 | -0.58392 | 2.2963E-02 | 3.0435E-02 | -1.617E-02 | 3.8909E-03 | -5.1482E-04 | 3.6222E-05 | -1.0223E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.01 | mm | 0.04 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.79 | mm | 0.0463 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.86 | mm | 0.0629 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 61.74 | mm | 0.494 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -38.59 | mm | 0.309 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
