# Miniature camera lens, 6 elements, 4.454 mm, f/2.2

- lens: US10281680B1/embodiment-1
- source: US10281680B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.454
- f_number: 2.2
- half_field_deg: 41.27
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.454 mm at f/2.2, with a half field of
41.27 degrees.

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
- Half field: 41.27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25 | air | stop in the patent, stop |
| 2 | 1.752 | 0.567 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 18.258 | 0.066 | air | 2 in the patent, asphere |
| 4 | 8.699 | 0.279 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.177 | 0.504 | air | 4 in the patent, asphere |
| 6 | -28.933 | 0.277 | 1.713 / 53.87 | 5 in the patent, element 3, asphere |
| 7 | -6.819 | 0.372 | air | 6 in the patent, asphere |
| 8 | -3.941 | 0.374 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -10.391 | 0.329 | air | 8 in the patent, asphere |
| 10 | 3.592 | 0.659 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | -14.321 | 0.655 | air | 10 in the patent, asphere |
| 12 | -1.333 | 0.319 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.815 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.24 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29717 | 4.3739E-03 | 7.2236E-04 | -2.6939E-02 | 1.6002E-03 | 4.6189E-03 | 1.7083E-02 | -2.2898E-02 |
| 3 | 155.33 | -1.1407E-01 | 1.1595E-01 | -4.1176E-02 | -5.0109E-02 | 5.1075E-03 | 1.4508E-02 | -5.7612E-03 |
| 4 | 45.101 | -1.4383E-01 | 2.0244E-01 | -6.1762E-02 | -4.5683E-02 | -6.7206E-03 | 1.5708E-02 | 5.5762E-03 |
| 5 | 4.5735 | -6.1669E-02 | 1.0058E-01 | -2.6182E-02 | 3.0071E-03 | -4.2448E-02 | 4.177E-02 | -1.1144E-02 |
| 6 | 0 | -1.0966E-01 | -2.2438E-02 | -1.03E-02 | -1.656E-02 | 5.0702E-02 | 1.5389E-03 | -7.9291E-03 |
| 7 | -14.927 | -9.0781E-02 | -3.9244E-02 | 1.1182E-02 | 1.9336E-02 | -1.0354E-02 | 5.2972E-03 | 2.0936E-03 |
| 8 | -41.652 | -1.0874E-01 | 7.5045E-02 | -1.2368E-02 | -1.1674E-03 | 1.5401E-03 | -1.5168E-03 | 3.275E-04 |
| 9 | -8.9428 | -1.1403E-01 | 6.1582E-02 | -2.0745E-03 | -2.3204E-03 | -3.18E-04 | 1.2679E-04 | 2.6325E-06 |
| 10 | -1.1958 | -6.9783E-02 | 2.6929E-03 | 3.4443E-04 | -9.0668E-04 | 6.039E-04 | -1.8913E-04 | 2.1978E-05 |
| 11 | 0 | 2.4293E-02 | -2.9137E-02 | 8.9826E-03 | -1.5641E-03 | 1.7356E-04 | -1.5131E-05 | 7.3669E-07 |
| 12 | -1.9323 | 2.1875E-02 | -1.5763E-02 | 5.809E-03 | -9.9116E-04 | 8.9574E-05 | -4.2338E-06 | 8.4539E-08 |
| 13 | -5.0091 | 6.5796E-03 | -8.0795E-03 | 2.6527E-03 | -5.138E-04 | 5.244E-05 | -2.6779E-06 | 5.9184E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.454 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.27 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
