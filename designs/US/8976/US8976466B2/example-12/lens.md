# Miniature camera lens, 5 elements, 3.76 mm

- lens: US8976466B2/example-12
- source: US8976466B2
- example: Example 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Imaging optical system and imaging
apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.76 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 2.439 | 0.81 | 1.74617 / 45.3 | element 1, asphere |
| 3 | -5.621 | 0.04 | air | asphere |
| 4 | -12.53 | 0.3 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 1.767 | 0.23 | air | asphere |
| 6 | 3.735 | 0.64 | 1.53463 / 56.22 | element 3, asphere |
| 7 | -13.818 | 0.47 | air | asphere |
| 8 | -2.04 | 0.5 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -0.967 | 0.37 | air | asphere |
| 10 | -14.358 | 0.37 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.457 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.237 | 1.05484E-02 | -2.17607E-02 | 1.62041E-02 | 4.95316E-05 | -4.72862E-03 |
| 3 | -98.818 | 3.37599E-02 | -2.30946E-02 | 6.82769E-03 | 4.00313E-04 | -5.60391E-03 |
| 4 | -568.257 | 4.74259E-03 | 8.16027E-02 | -8.12718E-02 | 1.06371E-02 | 0 |
| 5 | -0.237 | -1.31665E-01 | 2.01478E-01 | -1.51153E-01 | 3.63871E-02 | 0 |
| 6 | -27.435 | 1.73857E-02 | -3.86212E-02 | 5.89868E-02 | -1.92251E-02 | 0 |
| 7 | -977.799 | -3.68218E-02 | 2.84357E-02 | -6.29095E-02 | 2.72274E-02 | 0 |
| 8 | -0.361 | 5.5002E-03 | 6.83472E-02 | -5.88042E-02 | 1.02686E-02 | -9.37373E-04 |
| 9 | -2.465 | -8.02901E-03 | 5.67621E-03 | 2.12475E-02 | -8.44724E-03 | 6.87828E-04 |
| 10 | -631.392 | -4.27937E-02 | -3.35402E-03 | 3.61575E-03 | -2.62999E-04 | -2.38278E-05 |
| 11 | -9.13 | -5.81541E-02 | 1.60587E-02 | -4.15231E-03 | 5.66259E-04 | -3.2369E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
