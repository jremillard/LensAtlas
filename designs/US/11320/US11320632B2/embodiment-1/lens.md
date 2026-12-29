# Miniature camera lens, 7 elements, 4.3 mm

- lens: US11320632B2/embodiment-1
- source: US11320632B2
- example: Embodiment 1, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 1.57
- half_field_deg: 38.36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and mobile electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.3 mm, with a half field of 38.36 degrees.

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
- Half field: 38.36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8301 | 0.772 | 1.544 / 56.1 | element 1, asphere |
| 2 | 6.2991 | 0.1447 | air | asphere |
| 3 | 8.2729 | 0.2 | 1.661 / 20.4 | element 2, asphere |
| 4 | 3.5691 | 0.1696 | air | asphere |
| 5 | 3.7311 | 0.3337 | 1.544 / 56.1 | element 3, asphere |
| 6 | 3.762 | 0.047 | air | asphere |
| 7 | 2.6622 | 0.23 | 1.544 / 56.1 | element 4, asphere |
| 8 | 5.15 | 0.4686 | air | asphere |
| 9 | -1000 | 0.3109 | 1.661 / 20.4 | element 5, asphere |
| 10 | -1000 | 0.197 | air | asphere |
| 11 | 1000 | 0.5668 | 1.639 / 23.5 | element 6, asphere |
| 12 | -1000 | 0.1428 | air | asphere |
| 13 | 1.688 | 0.5353 | 1.534 / 55.7 | element 7, asphere |
| 14 | 1.173 | 0.2666 | air | asphere |
| 15 | infinity | 0.11 | 1.518 / 64.2 |  |
| 16 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.655 | 1.2E-02 | 9.7E-02 | -3.16E-01 | 6.1E-01 | -7.41E-01 | 5.64E-01 | -2.62E-01 |
| 2 | -24 | -1.3E-02 | -3.6E-02 | 4.1E-02 | -4.3E-02 | 4.3E-02 | -3.6E-02 | 2.1E-02 |
| 3 | -50.687 | -3.9E-02 | -3.1E-02 | 0 | 2.2E-01 | -4.42E-01 | 4.48E-01 | -2.55E-01 |
| 4 | 4.824 | -4.3E-02 | -6.3E-02 | 1.51E-01 | -3.83E-01 | 8.18E-01 | -1.051E+00 | 7.67E-01 |
| 5 | -12.799 | -8E-03 | 1.62E-01 | -9.39E-01 | 2.417E+00 | -3.962E+00 | 4.125E+00 | -2.59E+00 |
| 6 | -42.892 | -1.08E-01 | 3.17E-01 | -8.51E-01 | 1.291E+00 | -1.549E+00 | 1.597E+00 | -1.138E+00 |
| 7 | -0.353 | -2.37E-01 | 5.81E-01 | -1.663E+00 | 3.444E+00 | -5.297E+00 | 5.688E+00 | -3.834E+00 |
| 8 | -4.25 | -2.5E-02 | -4.2E-02 | 3.11E-01 | -1.013E+00 | 1.759E+00 | -1.809E+00 | 1.126E+00 |
| 9 | 0 | 8.3E-02 | -8.11E-01 | 2.302E+00 | -4.184E+00 | 5.047E+00 | -4.049E+00 | 2.072E+00 |
| 10 | 0 | 2.63E-01 | -1.139E+00 | 2.072E+00 | -2.444E+00 | 1.918E+00 | -9.91E-01 | 3.23E-01 |
| 11 | 0 | 4.63E-01 | -1.112E+00 | 1.591E+00 | -1.606E+00 | 1.086E+00 | -4.77E-01 | 1.3E-01 |
| 12 | 0 | 1.46E-01 | -1.7E-01 | 1.12E-01 | -6.3E-02 | 2.9E-02 | -9E-03 | 2E-03 |
| 13 | -10.824 | -2.01E-01 | 5.3E-02 | 1E-02 | -9E-03 | 2E-03 | 0 | 0 |
| 14 | -5.597 | -1.36E-01 | 6.3E-02 | -2.5E-02 | 8E-03 | -1E-03 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 6.8E-02 | -7E-03 |
| 2 | -7E-03 | 1E-03 |
| 3 | 7.9E-02 | -1E-02 |
| 4 | -2.88E-01 | 4.2E-02 |
| 5 | 9E-01 | -1.34E-01 |
| 6 | 4.54E-01 | -7.5E-02 |
| 7 | 1.427E+00 | -2.23E-01 |
| 8 | -3.97E-01 | 6.1E-02 |
| 9 | -6.1E-01 | 7.8E-02 |
| 10 | -6E-02 | 5E-03 |
| 11 | -2E-02 | 1E-03 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.66 | mm | 0.0773 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 173.727 | mm | 1.39 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.811 | mm | 0.0785 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12226873.6 | mm | 97800 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 782.559 | mm | 6.26 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -11.283 | mm | 0.0903 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants, aspheric terms.
- All 14 lens faces are aspheric. The patent gives Fno 1.57, but with coefficients printed to only
  three decimals the outer rays can't be traced at that aperture, so no F-number is set.
- Aperture: the text prints this F-number.
