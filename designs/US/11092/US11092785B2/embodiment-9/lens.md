# Miniature camera lens, 5 elements, 3.77 mm, f/2.1

- lens: US11092785B2/embodiment-9
- source: US11092785B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.77
- f_number: 2.1
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.77 mm
at f/2.1, with a half field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.344 | air | stop |
| 2 | 1.293 | 0.535 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.923 | 0.111 | air | asphere |
| 4 | 13.584 | 0.18 | 1.686 / 18.4 | element 2, asphere |
| 5 | 4.02 | 0.171 | air | asphere |
| 6 | infinity | 0.143 | air |  |
| 7 | 186.22 | 0.312 | 1.614 / 26 | element 3, asphere |
| 8 | -28.921 | 0.509 | air | asphere |
| 9 | 5.723 | 0.336 | 1.614 / 26 | element 4, asphere |
| 10 | 5.077 | 0.31 | air | asphere |
| 11 | 2.423 | 0.808 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.549 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.16285 | -2.8725E-02 | 1.3024E-01 | -6.398E-01 | 1.5743E+00 | -2.3324E+00 | 1.8246E+00 | -6.3497E-01 |
| 3 | 17.473 | -1.2762E-01 | 7.3749E-02 | -1.2671E-02 | 7.2644E-02 | -4.288E-01 | 4.9417E-01 | -2.2101E-01 |
| 4 | 90.679 | -1.6512E-01 | 5.4311E-01 | -5.7836E-01 | 8.9022E-01 | -1.5631E+00 | 1.7184E+00 | -7.5484E-01 |
| 5 | -16.49 | -3.0215E-02 | 2.7336E-01 | 1.2999E+00 | -5.9629E+00 | 1.2728E+01 | -1.3506E+01 | 6.1032E+00 |
| 7 | 99 | -2.4172E-01 | -1.7823E-02 | 4.2694E-01 | -2.1405E+00 | 5.2062E+00 | -6.4841E+00 | 3.4595E+00 |
| 8 | -99 | -2.2498E-01 | 2.1815E-01 | -1.4974E+00 | 6.2393E+00 | -1.6294E+01 | 2.6879E+01 | -2.7012E+01 |
| 9 | -29.133 | -1.1761E-01 | 3.1278E-01 | -9.7602E-01 | 1.5543E+00 | -1.6873E+00 | 1.2118E+00 | -5.6199E-01 |
| 10 | -99 | -1.8321E-01 | 4.5455E-01 | -7.9211E-01 | 8.1569E-01 | -5.6028E-01 | 2.5576E-01 | -7.2683E-02 |
| 11 | -2.9808 | -4.0794E-01 | 3.348E-01 | -2.0536E-01 | 9.2379E-02 | -2.792E-02 | 5.4467E-03 | -6.5766E-04 |
| 12 | -1.0972 | -2.6857E-01 | 1.5734E-01 | -7.1926E-02 | 2.1422E-02 | -3.7993E-03 | 3.3483E-04 | -3.178E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 1.5101E+01 | -3.5697E+00 |
| 9 | 1.5704E-01 | -1.9948E-02 |
| 10 | 1.1484E-02 | -7.6697E-04 |
| 11 | 4.4763E-05 | -1.3153E-06 |
| 12 | -1.5783E-06 | 7.9179E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.77 | mm | 0.0151 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.39 | mm | 0.0671 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 40.81 | mm | 0.326 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -91.34 | mm | 0.731 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.87 | mm | 0.095 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
