# Telephoto lens, 4 elements, 16.22 mm, f/2.74

- lens: US12436364B2/embodiment-3
- source: US12436364B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.22
- f_number: 2.74
- half_field_deg: 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 16.22 mm at f/2.74, with a half field of 10.5 degrees.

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
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.072 | air | stop |
| 2 | 26.3932 | 1.114 | 1.523 / 58.7 | element 1, asphere |
| 3 | -10.2954 | 0.065 | air | asphere |
| 4 | 3.6678 | 0.855 | 1.544 / 56 | element 2, asphere |
| 5 | 6.3019 | 0.04 | air | asphere |
| 6 | 4.3335 | 0.597 | 1.614 / 25.6 | element 3, asphere |
| 7 | 2.36 | 1.094 | air | asphere |
| 8 | -6.2436 | 0.55 | 1.544 / 56 | element 4, asphere |
| 9 | -6.5817 | 0.59 | air | asphere |
| 10 | infinity | 0.352 | air |  |
| 11 | infinity | 12.912 | 1.516 / 64.1 |  |
| 12 | infinity | 0.51 | air |  |
| 13 | infinity | 0.21 | 1.516 / 64.1 |  |
| 14 | infinity | 1.028 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.81894 | 2.929214E-04 | -2.850258E-04 | 3.790171E-06 | 2.031667E-06 | -6.424625E-08 | 0 | 0 |
| 3 | 6.57961 | -1.031422E-03 | 8.76593E-05 | 9.36401E-06 | -1.140518E-07 | 4.492627E-08 | 0 | 0 |
| 4 | -2.40187 | 2.733593E-03 | 2.538302E-04 | -8.395495E-05 | 1.746961E-05 | -1.050279E-06 | -3.371264E-07 | 3.35572E-08 |
| 5 | -6.47716 | 4.996895E-03 | 2.566433E-04 | 3.714068E-03 | -4.094841E-03 | 1.955945E-03 | -5.410232E-04 | 9.256447E-05 |
| 6 | -2.43617 | -4.477443E-03 | -2.623532E-03 | 6.947904E-03 | -6.233023E-03 | 2.873408E-03 | -7.85028E-04 | 1.336801E-04 |
| 7 | 0 | -1.711391E-02 | -6.657428E-03 | 6.29155E-03 | -5.122007E-03 | 2.418542E-03 | -6.60152E-04 | 1.027515E-04 |
| 8 | 0 | 1.562196E-02 | -4.700573E-03 | 4.004232E-03 | -3.34647E-03 | 1.711679E-03 | -5.257172E-04 | 9.75938E-05 |
| 9 | 0 | 1.255193E-02 | -2.464441E-03 | 2.577253E-03 | -2.197389E-03 | 1.209456E-03 | -4.05729E-04 | 8.234783E-05 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 5 | -9.693053E-06 | 5.710599E-07 | -1.45198E-08 |
| 6 | -1.400453E-05 | 8.281264E-07 | -2.117086E-08 |
| 7 | -8.166246E-06 | 2.279725E-07 | 0 |
| 8 | -1.006214E-05 | 4.39177E-07 | 0 |
| 9 | -9.334252E-06 | 4.51694E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.22 | mm | 0.0649 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.31 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.47 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.54 | mm | 0.0763 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -523.42 | mm | 4.19 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
