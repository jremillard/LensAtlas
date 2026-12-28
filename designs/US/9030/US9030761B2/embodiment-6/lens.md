# Miniature camera lens, 3 elements, 2.94 mm, f/2.95

- lens: US9030761B2/embodiment-6
- source: US9030761B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.95
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.94 mm at f/2.95, with a half field of
41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.684 | 0.52 | 1.633 / 23.4 | element 1, asphere |
| 2 | -37.2 | 0.035 | air | asphere |
| 3 | infinity | 0.546 | air | stop |
| 4 | -1.467 | 0.623 | 1.53 / 55.8 | element 2, asphere |
| 5 | -1.108 | 0.247 | air | asphere |
| 6 | -100 | 0.628 | 1.543 / 56.5 | element 3, asphere |
| 7 | 69.061 | 0.77 | air | asphere |
| 8 | infinity | 0.33 | 1.517 / 64.2 |  |
| 9 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -18.497 | 5.2975E-02 | 1.0992E-01 | -2.6978E-01 | 9.1571E-03 | 7.7993E-02 | 6.8894E-01 | -7.8371E-01 |
| 2 | -90 | 1.4871E-01 | -1.2147E+00 | 3.2567E+00 | -4.9744E-01 | -2.0319E+00 | -4.8005E+00 | -4.096E+01 |
| 4 | 0.4061 | -1.6938E-01 | 4.3158E-01 | 3.9655E-01 | -5.1112E-01 | 8.0052E-03 | -3.2178E-05 | -9.8368E-05 |
| 5 | 0.046024 | 5.0599E-02 | -5.1487E-03 | 1.2162E-01 | 9.3797E-02 | 8.451E-05 | -3.3301E-04 | -1.3275E-03 |
| 6 | 90 | 1.8474E-02 | 1.419E-01 | -6.9049E-01 | 9.4075E-01 | -6.3236E-01 | 2.0663E-01 | -2.7206E-02 |
| 7 | -35.029 | 9.4152E-02 | -1.3921E-01 | 5.5464E-02 | -7.9233E-03 | -1.0842E-03 | 1.7593E-04 | 6.6956E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.34 | mm | 0.0427 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -75.08 | mm | 0.601 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
