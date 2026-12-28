# Miniature camera lens, 6 elements, 3.31 mm, f/1.5

- lens: US10908390B2/example-5
- source: US10908390B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.31
- f_number: 1.5
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.31 mm at f/1.5, with a half field of 40.9 degrees.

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
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33 | air | stop |
| 2 | 2.1406 | 0.602 | 1.544 / 55.57 | element 1, asphere |
| 3 | 23.5863 | 0.0155 | air | asphere |
| 4 | 2.04 | 0.2 | 1.661 / 20.37 | element 2, asphere |
| 5 | 1.5565 | 0.4607 | air | asphere |
| 6 | -500 | 0.7983 | 1.535 / 55.66 | element 3, asphere |
| 7 | -5.9204 | 0.1839 | air | asphere |
| 8 | -1.7552 | 0.2 | 1.661 / 20.37 | element 4, asphere |
| 9 | -3.311 | 0.02 | air | asphere |
| 10 | 1.7315 | 0.5954 | 1.535 / 55.66 | element 5, asphere |
| 11 | 7.6813 | 0.2981 | air | asphere |
| 12 | 1.1024 | 0.4697 | 1.535 / 55.66 | element 6, asphere |
| 13 | 0.8213 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2771 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.6796622 | 8.381799E-03 | -2.544149E-02 | 4.589624E-02 | -3.557469E-02 | 1.302894E-02 | 0 | 0 |
| 3 | 0 | -1.099758E-01 | 3.616598E-01 | -5.537791E-01 | 4.972717E-01 | -2.392764E-01 | 4.657713E-02 | 0 |
| 4 | -9.274124 | -1.478949E-01 | 3.27249E-01 | -4.874659E-01 | 4.203706E-01 | -2.025236E-01 | 3.331014E-02 | 0 |
| 5 | -10.25021 | 1.256214E-01 | -3.273668E-01 | 5.257101E-01 | -4.858429E-01 | 2.157886E-01 | -3.471765E-02 | 0 |
| 6 | 0 | -4.102049E-02 | -4.453791E-02 | 5.828174E-02 | -6.201838E-02 | 2.798847E-02 | -8.906783E-04 | 0 |
| 7 | 16.9 | -1.221947E-01 | 7.80565E-02 | -9.097921E-02 | -7.294586E-02 | 2.010423E-01 | -1.257541E-01 | 2.564746E-02 |
| 8 | 0 | 2.443058E-02 | 2.82891E-01 | -6.150904E-01 | 5.80635E-01 | -2.48242E-01 | 3.958836E-02 | -4.227878E-04 |
| 9 | -0.2221992 | -1.197585E-01 | 2.564806E-01 | -3.131831E-01 | 2.275702E-01 | -8.32796E-02 | 1.1171424E-02 | 4.023797E-05 |
| 10 | -2.404203 | -6.687427E-02 | 8.017958E-02 | -8.725373E-02 | 4.46379E-02 | -1.358618E-02 | 2.046545E-03 | -9.495191E-05 |
| 11 | 14.00162 | 4.082776E-02 | -1.370791E-02 | -2.100245E-02 | 9.384027E-03 | -1.748148E-03 | 8.202074E-05 | 6.984873E-06 |
| 12 | -1.973073 | -4.141993E-01 | 2.103464E-01 | -8.188859E-02 | 2.816204E-02 | -7.313164E-03 | 1.12584E-03 | -7.291178E-05 |
| 13 | -2.328997 | -2.609294E-01 | 1.718168E-01 | -7.881612E-02 | 2.320075E-02 | -4.006187E-03 | 3.644964E-04 | -1.344956E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.31 | mm | 0.0132 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
