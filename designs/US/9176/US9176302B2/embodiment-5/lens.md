# Miniature camera lens, 5 elements, 3.817 mm, f/1.9

- lens: US9176302B2/embodiment-5
- source: US9176302B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.817
- f_number: 1.9
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte, Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.817 mm at f/1.9, with a half field of 37.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.65614 | 0.605 | 1.5441 / 56.12 | element 1, asphere |
| 2 | -18.31289 | 0.05 | air | asphere |
| 3 | 6.4344 | 0.34 | 1.6355 / 23.97 | element 2, asphere |
| 4 | 2.01053 | 0.355 | air | asphere |
| 5 | 56.03063 | 0.38 | 1.5441 / 56.12 | element 3, asphere |
| 6 | -18.67676 | 0.34 | air | asphere |
| 7 | -2.37114 | 0.52 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -0.78669 | 0.07 | air | asphere |
| 9 | 5.878 | 0.475 | 1.5441 / 56.12 | element 5, asphere |
| 10 | 0.75939 | 0.5 | air | asphere |
| 11 | infinity | 0.3 | 1.5441 / 56.12 |  |
| 12 | infinity | 0.615 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.6677 | 6.9401E-03 | 2.4205E-03 | -4.4637E-02 | 1.9632E-02 | -8.5167E-03 | -1.5462E-01 | 1.2156E-01 |
| 2 | -433.37 | -5.4797E-02 | -8.942E-02 | 2.4258E-02 | -6.6732E-02 | 4.5657E-02 | 4.1137E-02 | -4.9494E-02 |
| 3 | -50.643 | -5.2079E-02 | -9.3434E-02 | 1.0738E-01 | -7.3691E-02 | 7.0797E-02 | 1.2386E-02 | -2.7316E-02 |
| 4 | -0.58141 | -1.7187E-02 | 2.3952E-02 | 6.016E-02 | -8.1253E-02 | 7.367E-02 | -3.3502E-03 | -1.6693E-02 |
| 5 | -1085.6 | -1.6284E-02 | -1.228E-02 | 1.8741E-02 | 0 | 0 | 0 | 0 |
| 6 | 199.42 | -2.0834E-02 | 5.6284E-03 | 3.6947E-04 | 0 | 0 | 0 | 0 |
| 7 | 1.4629 | 4.0029E-02 | -5.2821E-02 | 5.5559E-02 | -1.7417E-02 | 3.3106E-04 | -2.0623E-04 | 1.1533E-03 |
| 8 | -4.0994 | -1.1206E-01 | 5.0696E-02 | -1.3617E-02 | 1.1581E-02 | -8.3457E-04 | 3.468E-05 | -2.004E-04 |
| 9 | 5.8812 | -1.2595E-01 | 2.4112E-02 | 3.6226E-04 | -4.7267E-04 | 1.4286E-05 | 1.4447E-05 | -2.524E-06 |
| 10 | -6.0811 | -6.9529E-02 | 1.9893E-02 | -5.368E-03 | 7.8527E-04 | -4.2012E-05 | -3.8464E-06 | 4.199E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.817 | mm | 0.0153 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
