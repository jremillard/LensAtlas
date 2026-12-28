# Zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.62 to 6.16

- lens: US7952811B2/embodiment-6
- source: US7952811B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 17.47
- f_number: 2.62 to 6.16
- half_field_deg: 47.82 to 12.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 6
elements and 8 aspheric surfaces. The focal length is 3.71 to 17.47 mm at f/2.62 to 6.16, with a
half field of 47.82 to 12.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.62 | 47.82 | 17.445 | 4.024 | 1.9 |
| 2 | 8 | 3.65 | 25.99 | 5.842 | 8.666 | 2.399 |
| 3 | 17.47 | 6.16 | 12.58 | 0.997 | 20.583 | 1.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.075 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.554 | 2.324 | air | asphere |
| 3 | 10.347 | 1.976 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 20.151 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 5.641 | 2.2 | 1.58913 / 61.3 | element 3, asphere |
| 7 | -13.174 | 0.135 | air | asphere |
| 8 | 9.067 | 1.284 | 1.83481 / 42.7 | element 4 |
| 9 | -11.209 | 0.4 | 1.69895 / 30.1 | element 5 |
| 10 | 3.533 | d10 | air |  |
| 11 | 19.958 | 1.807 | 1.61881 / 63.9 | element 6, asphere |
| 12 | -18.367 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51872 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.51872 / 64.2 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.8666E-04 | -1.24374E-05 | 1.16122E-07 | -4.53947E-10 |
| 2 | -0.433318 | -3.89404E-04 | 6.04487E-05 | -2.28709E-06 | 1.93496E-08 |
| 3 | 0.196969 | -9.03955E-04 | 4.4698E-05 | -1.32403E-06 | 1.5984E-08 |
| 4 | -0.209914 | -6.84772E-04 | 2.96321E-05 | -1.06849E-06 | 1.6105E-08 |
| 6 | 0 | -1.33518E-03 | -7.7668E-05 | 1.41643E-06 | -6.13783E-07 |
| 7 | 0 | -3.52216E-05 | -9.73671E-05 | 5.80603E-06 | -8.3659E-07 |
| 11 | 0 | 1.08094E-03 | -7.62916E-05 | 3.90179E-06 | -1.01998E-07 |
| 12 | 0 | 2.0218E-03 | -1.0859E-04 | 4.02578E-06 | -9.24378E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 8 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 17.47 | mm | 0.0699 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
