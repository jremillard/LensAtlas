# Miniature camera lens, 6 elements, 3.14 mm, f/2.2

- lens: US9316811B2/embodiment-2
- source: US9316811B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.14
- f_number: 2.2
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.14 mm at f/2.2, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.132 | air | stop |
| 2 | 1.468 | 0.592 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.064 | 0.059 | air | asphere |
| 4 | -2.501 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | -12.233 | 0.377 | air | asphere |
| 6 | 9.276 | 0.252 | 1.634 / 23.8 | element 3, asphere |
| 7 | 12.456 | 0.231 | air | asphere |
| 8 | -2.153 | 0.863 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.682 | 0.161 | air | asphere |
| 10 | -8.598 | 0.244 | 1.555 / 36.3 | element 5, asphere |
| 11 | 0.951 | 0.091 | air | asphere |
| 12 | 2.583 | 0.25 | 1.614 / 25.6 | element 6, asphere |
| 13 | 1.884 | 0.36 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.234 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.3989 | 1.5669E-01 | -3.0009E-02 | -3.064E-01 | 8.1572E-01 | -1.0658E+00 | 6.237E-01 | -2.4369E-01 |
| 3 | -90 | 1.8082E-02 | 5.1895E-02 | -8.6886E-01 | 2.2042E+00 | -3.0319E+00 | 1.8568E+00 | -3.4851E-01 |
| 4 | -42.438 | -7.6133E-02 | 5.7183E-01 | -2.1055E+00 | 4.2257E+00 | -4.9317E+00 | 2.9184E+00 | -6.2459E-01 |
| 5 | -1 | 1.3488E-01 | -4.376E-01 | 1.1243E+00 | -2.3828E+00 | 2.891E+00 | -1.8882E+00 | 4.2267E-01 |
| 6 | -59.841 | -1.7552E-01 | -8.8493E-01 | 3.0501E+00 | -7.5988E+00 | 1.0247E+01 | -7.0617E+00 | 1.8139E+00 |
| 7 | 53.96 | -9.2805E-02 | -3.0122E-01 | 7.6383E-01 | -1.1459E+00 | 1.1573E+00 | -5.7211E-01 | 1.0572E-01 |
| 8 | -0.79894 | 8.1209E-03 | 1.5484E-02 | 5.9591E-03 | 2.6931E-03 | 3.7597E-04 | 6.9673E-04 | 9.427E-04 |
| 9 | -4.2519 | -4.1283E-01 | 7.8749E-01 | -1.2411E+00 | 1.2479E+00 | -7.6647E-01 | 2.6252E-01 | -3.7591E-02 |
| 10 | -59.525 | -2.9036E-01 | 4.674E-01 | -5.6216E-01 | 3.9392E-01 | -1.513E-01 | 2.96E-02 | -2.3067E-03 |
| 11 | -11.081 | -3.6603E-01 | 5.3583E-01 | -3.9322E-01 | 1.5937E-01 | -3.6639E-02 | 4.407E-03 | -2.1298E-04 |
| 12 | 0.0077366 | -1.9987E-01 | 1.7819E-01 | -7.7028E-02 | 8.4384E-03 | 2.3977E-03 | -6.5069E-04 | 4.2224E-05 |
| 13 | -0.36443 | -1.0062E-01 | -2.4222E-02 | 4.9863E-02 | -2.8291E-02 | 7.2607E-03 | -8.5348E-04 | 3.625E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.23 | mm | 0.0178 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.01 | mm | 0.0401 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 55.61 | mm | 0.445 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.53 | mm | 0.0122 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.11 | mm | 0.105 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
