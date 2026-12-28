# Miniature camera lens, 6 elements, 7.04 mm, f/2

- lens: US9753258B2/example-7
- source: US9753258B2
- example: Numerical Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.04
- f_number: 2
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of seven
optical elements". It has 6 elements and 14 aspheric surfaces. The focal length is 7.04 mm at f/2,
with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.563 | air | stop |
| 2 | 3.185 | 0.955 | 1.544 / 55.57 | element 1, asphere |
| 3 | 21.247 | 0.161 | air | asphere |
| 4 | 4.17 | 0.269 | 1.639 / 23.25 | element 2, asphere |
| 5 | 3.092 | 0.479 | air | asphere |
| 6 | 35.925 | 0.904 | 1.535 / 55.66 | element 3, asphere |
| 7 | -5.595 | 0.23 | air | asphere |
| 8 | -3.159 | 1.123 | 1.614 / 25.58 | element 4, asphere |
| 9 | -6.352 | 0.066 | air | asphere |
| 10 | infinity | 0.5 | 1.535 / 55.66 | asphere |
| 11 | infinity | 0.314 | air | asphere |
| 12 | 3.815 | 0.92 | 1.544 / 55.57 | element 5, asphere |
| 13 | 8.008 | 0.954 | air | asphere |
| 14 | -24.533 | 0.917 | 1.535 / 55.66 | element 6, asphere |
| 15 | 3.921 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.637 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.036E-03 | -3.033E-03 | 3.428E-03 | -1.775E-03 | 5.42E-04 | -8.54E-05 | 5.834E-06 |
| 3 | -9.541 | -5.014E-03 | -1.288E-03 | 8.005E-03 | -6.544E-03 | 2.647E-03 | -5.469E-04 | 4.528E-05 |
| 4 | -8.827 | -3.517E-02 | 2.86E-03 | 1.043E-02 | -1.004E-02 | 4.501E-03 | -1.043E-03 | 9.707E-05 |
| 5 | -6.537 | -2.61E-02 | 4.174E-03 | -5.571E-04 | -1.499E-04 | 8.451E-05 | -2.129E-05 | 2.963E-06 |
| 6 | 0 | -1.476E-02 | 3.283E-03 | -7.073E-03 | 4.614E-03 | -1.821E-03 | 4.294E-04 | -4.494E-05 |
| 7 | 4.743 | -8.479E-03 | -1.782E-03 | -1.588E-03 | 1.072E-03 | -3.03E-04 | 4.267E-05 | -2.475E-06 |
| 8 | -4.879 | -2.167E-02 | 1.257E-03 | -1.425E-03 | 8.097E-04 | -2.776E-04 | 4.764E-05 | -2.466E-06 |
| 9 | 0 | -4.712E-03 | 4.8E-04 | -3.037E-05 | 2.057E-06 | 3.13E-06 | 4.711E-07 | 0 |
| 10 | 0 | -4.1587E-04 | -9.942E-05 | -1.53E-05 | -3.813E-06 | 8.76E-07 | 4.518E-07 | -5.702E-08 |
| 11 | 0 | -1.304E-02 | 1.818E-03 | 2.816E-04 | -1.019E-04 | 8.705E-06 | 1.472E-07 | -4.186E-08 |
| 12 | -7.888 | 6.314E-03 | -1.007E-02 | 2.746E-03 | -4.385E-04 | 3.628E-05 | -1.265E-06 | 8.138E-09 |
| 13 | 0 | 1.824E-02 | -1.258E-02 | 3.014E-03 | -4.332E-04 | 3.706E-05 | -1.704E-06 | 3.209E-08 |
| 14 | 0 | -2.214E-02 | 1.134E-03 | 2.653E-04 | -3.732E-05 | 1.907E-06 | -3.835E-08 | 0 |
| 15 | -0.4352 | -3.253E-02 | 4.438E-03 | -5.084E-04 | 4.074E-05 | -2.029E-06 | 5.469E-08 | -6.089E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.04 | mm | 0.0282 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
