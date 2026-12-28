# Wide-angle lens, 6 elements, 2.31 mm, f/2.24

- lens: US10642000B2/example-2
- source: US10642000B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.31
- f_number: 2.24
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.31 mm at f/2.24, with a half field
of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.5609 | 0.436 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.06221 | 0.367 | air | asphere |
| 3 | -7.88884 | 0.38 | 1.5439 / 55.95 | element 2, asphere |
| 4 | -3.90747 | -0.01 | air | asphere |
| 5 | infinity | 0.079 | air | stop in the patent, stop |
| 6 | -33.73262 | 0.508 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -3.0487 | 0.076 | air | 6 in the patent, asphere |
| 8 | 3.08079 | 0.268 | 1.6448 / 22.44 | 7 in the patent, element 4, asphere |
| 9 | 2.43726 | 0.116 | air | 8 in the patent, asphere |
| 10 | -11.36811 | 1.32 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -0.79014 | 0.066 | air | 10 in the patent, asphere |
| 12 | 2.49374 | 0.55 | 1.615 / 25.92 | 11 in the patent, element 6, asphere |
| 13 | 0.71293 | 0.69 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.442 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 194.99 | 1.171E-01 | -3.072E-02 | -1.7451E-03 | 1.3702E-02 | -1.4561E-02 | 6.7712E-03 | -1.4756E-03 |
| 2 | 20.688 | 1.738E-01 | 7.2233E-02 | -3.5467E-01 | 5.0427E-01 | -4.6732E-01 | 1.0324E-01 | 4.2441E-02 |
| 3 | 13.135 | 4.4499E-03 | -6.8791E-02 | 1.7519E-02 | 7.2647E-02 | 7.9966E-02 | 7.6599E-02 | -2.0719E-01 |
| 4 | -31.438 | -1.3182E-02 | 3.6309E-02 | -2.3359E-01 | -2.86E-01 | 3.9538E+00 | 1.6414E+01 | -4.8301E+01 |
| 6 | 0 | -1.8912E-02 | -2.568E-01 | 6.7039E-02 | 2.9072E-01 | -2.6442E-01 | -5.1332E-01 | 5.5923E+00 |
| 7 | 6.5918 | -6.0388E-01 | 1.2558E+00 | -2.6341E+00 | 2.9708E+00 | -1.4929E+00 | -3.8415E-03 | 2.9478E-01 |
| 8 | 5.07 | -7.056E-01 | 1.0085E+00 | -1.816E+00 | 2.1248E+00 | -1.0799E+00 | 1.8865E-01 | -7.6606E-02 |
| 9 | -13.155 | -5.3367E-02 | -1.6006E-01 | 4.2942E-01 | -5.3717E-01 | 3.1689E-01 | -6.8439E-02 | -2.9578E-03 |
| 10 | 39.694 | 1.3801E-01 | -1.9539E-01 | 3.1465E-01 | -3.623E-01 | 2.0634E-01 | -4.3831E-02 | 3.2581E-04 |
| 11 | -1.9244 | 8.0159E-02 | -2.8168E-01 | 3.1808E-01 | -2.1615E-01 | 8.4997E-02 | -1.3625E-02 | 3.1478E-04 |
| 12 | -46.34 | -2.9422E-02 | -1.8708E-01 | 1.9923E-01 | -1.1269E-01 | 3.3557E-02 | -4.9184E-03 | 3.274E-04 |
| 13 | -4.2297 | -1.0729E-01 | 3.975E-02 | -6.9389E-03 | -1.1954E-03 | 7.6501E-04 | -1.3206E-04 | 8.1509E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.31 | mm | 0.00924 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.691 | mm | 0.102 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.772 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.126 | mm | 0.049 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -21.629 | mm | 0.173 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.834 | mm | 0.0147 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.0 deg | 2.946 | mm | 0.0589 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
