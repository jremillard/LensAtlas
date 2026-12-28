# Miniature camera lens, 8 elements, 6.064 mm, f/2.4

- lens: US11885935B2/embodiment-2
- source: US11885935B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.064
- f_number: 2.4
- half_field_deg: 22.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 8 elements and 16 aspheric surfaces. The focal length is 6.064 mm at f/2.4, with a
half field of 22.15 degrees.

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
- Half field: 22.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.553 | air | stop in the patent, stop |
| 2 | 1.687 | 0.755 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 9.22 | 0.053 | air | 2 in the patent, asphere |
| 4 | 6.769 | 0.27 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 15.6 | 0.091 | air | 4 in the patent, asphere |
| 6 | 15.376 | 0.22 | 1.64 / 23.54 | 5 in the patent, element 3, asphere |
| 7 | 2.732 | 0.419 | air | 6 in the patent, asphere |
| 8 | 15.526 | 0.414 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 22.286 | 0.534 | air | 8 in the patent, asphere |
| 10 | -12.889 | 0.382 | 1.64 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | -8.742 | 0.056 | air | 10 in the patent, asphere |
| 12 | -11.755 | 0.479 | 1.64 / 23.54 | 11 in the patent, element 6, asphere |
| 13 | -9.889 | 0.746 | air | 12 in the patent, asphere |
| 14 | -19.107 | 0.25 | 1.5444 / 55.82 | 13 in the patent, element 7, asphere |
| 15 | 3.746 | 0.193 | air | 14 in the patent, asphere |
| 16 | -31.02 | 0.5 | 1.64 / 23.54 | 15 in the patent, element 8, asphere |
| 17 | -24.507 | 0.305 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.174 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10706 | 4.8117E-03 | -2.5767E-03 | 1.0734E-02 | -1.0779E-02 | 5.2883E-03 | 8.6287E-05 | -5.562E-04 |
| 3 | -5.8343 | -7.5977E-03 | -4.5175E-03 | -4.91E-04 | -2.6041E-05 | 6.4526E-05 | 1.2765E-04 | 1.3807E-04 |
| 4 | -15.284 | -8.6599E-03 | -6.3945E-03 | -3.8615E-03 | 8.4698E-04 | 1.9105E-03 | 1.0869E-03 | 1.5019E-04 |
| 5 | -887.8 | -3.2752E-02 | 1.1249E-02 | 2.1076E-01 | -3.4456E-01 | 2.2821E-01 | -6.1986E-02 | 7.6556E-03 |
| 6 | -1000 | -1.0669E-01 | 2.0148E-01 | 1.4538E-01 | -5.5032E-01 | 4.764E-01 | -1.6754E-01 | 1.8777E-02 |
| 7 | -1.7293 | -6.7132E-02 | 2.9634E-01 | -9.1009E-02 | -1.2324E-01 | 9.903E-02 | 4.085E-03 | -1.4362E-02 |
| 8 | -78.488 | -2.5625E-02 | 7.9031E-02 | 1.3176E-01 | -2.283E-01 | 1.5162E-01 | -4.2792E-02 | 1.3913E-03 |
| 9 | 0.43234 | -3.4369E-02 | 5.9894E-02 | 6.82E-02 | -1.3524E-01 | 8.8231E-02 | -1.6498E-02 | -5.4375E-03 |
| 10 | -69.707 | -5.1379E-02 | 6.978E-03 | -1.647E-02 | 5.4213E-04 | -2.2334E-03 | -4.6769E-03 | 2.7969E-03 |
| 11 | 17.462 | -3.764E-03 | -1.5487E-02 | 1.1938E-03 | -3.5307E-03 | -3.691E-04 | 7.3425E-04 | 5.1557E-04 |
| 12 | 57.953 | -2.4857E-02 | 5.1963E-03 | -2.6148E-04 | 2.3815E-03 | 5.7801E-04 | 1.1544E-04 | -1.7682E-04 |
| 13 | 29.214 | -4.2863E-02 | 8.7266E-03 | 3.6028E-03 | -5.2634E-04 | 7.4783E-05 | 3.4424E-05 | -3.2579E-05 |
| 14 | -479.96 | -1.6282E-01 | -2.8542E-02 | 7.5687E-02 | -3.4952E-02 | 3.0865E-03 | 1.5875E-03 | -2.8709E-04 |
| 15 | 0.51822 | -1.7536E-01 | 3.0229E-02 | 3.1747E-02 | -2.7239E-02 | 8.8658E-03 | -1.3796E-03 | 8.7449E-05 |
| 16 | 124.01 | -9.8218E-02 | 9.4986E-02 | -4.9341E-02 | 1.3964E-02 | -2.3246E-03 | 2.2488E-04 | -9.7197E-06 |
| 17 | 43.724 | -8.7765E-02 | 7.0336E-02 | -3.171E-02 | 8.0434E-03 | -1.1787E-03 | 9.0999E-05 | -2.592E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.064 | mm | 0.0243 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.15 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
