# Miniature camera lens, 5 elements, 4.19 mm, f/2.6

- lens: US8736977B2/embodiment-7
- source: US8736977B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2.6
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.19 mm at f/2.6, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.78063 | 0.565 | 1.544 / 55.9 | element 1, asphere |
| 2 | -10.9814 | -0.02 | air | asphere |
| 3 | infinity | 0.16 | air | stop |
| 4 | -5.045 | 0.24 | 1.633 / 23.4 | element 2, asphere |
| 5 | -27.4725 | 0.521 | air | asphere |
| 6 | -1.52957 | 0.262 | 1.633 / 23.4 | element 3, asphere |
| 7 | -2.03364 | 0.473 | air | asphere |
| 8 | -1.90738 | 0.537 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.67583 | 0.05 | air | asphere |
| 10 | 2.42618 | 1.181 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.61651 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.39107 | 2.53158E-02 | -2.9675E-02 | 3.50828E-02 | -5.0363E-02 | 0 | 0 | 0 |
| 2 | -90 | -2.67951E-02 | 2.31688E-03 | -3.42562E-02 | 4.13207E-03 | 0 | 0 | 0 |
| 4 | -13.7733 | 2.35738E-03 | 1.61351E-02 | -1.86944E-02 | 0 | 0 | 0 | 0 |
| 5 | -40.1992 | -2.79672E-02 | -3.27351E-03 | -4.91522E-02 | 0 | 0 | 0 | 0 |
| 6 | 0.496258 | -1.21043E-01 | 6.43241E-02 | -2.22594E-02 | 6.3619E-02 | 0 | 0 | 0 |
| 7 | -0.222542 | -2.13186E-02 | 3.06813E-02 | 1.23991E-02 | 2.43583E-02 | 0 | 0 | 0 |
| 8 | 0.693234 | 2.63236E-01 | -2.46402E-01 | 1.49732E-01 | -5.23644E-02 | 7.82251E-03 | 0 | 0 |
| 9 | -0.798498 | 4.39954E-02 | -1.38651E-02 | 5.04755E-03 | -7.98703E-03 | 8.31541E-03 | -3.16451E-03 | 3.88477E-04 |
| 10 | -5.11259 | -1.31948E-01 | 6.2504E-02 | -1.40443E-02 | 1.72218E-03 | -1.0744E-04 | 2.46708E-06 | 0 |
| 11 | -4.30749 | -6.076E-02 | 2.02565E-02 | -4.6029E-03 | 6.23448E-04 | -4.24228E-05 | 1.0213E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.81 | mm | 0.0785 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.21 | mm | 0.0977 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.96 | mm | 0.112 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.42 | mm | 0.147 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
