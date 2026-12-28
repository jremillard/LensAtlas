# Miniature camera lens, 6 elements, 4.24 mm, f/2.49

- lens: US11841550B2/embodiment-1
- source: US11841550B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.49
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.24 mm at f/2.49, with a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.165 | air | stop |
| 2 | -2.199 | 0.422 | 1.669 / 19.5 | element 1, asphere |
| 3 | -2.605 | 0.05 | air | asphere |
| 4 | -9.923 | 0.649 | 1.544 / 56 | element 2, asphere |
| 5 | -2.128 | 0.08 | air | asphere |
| 6 | infinity | 3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.05 | air |  |
| 8 | 124.212 | 0.244 | 1.669 / 19.5 | element 3, asphere |
| 9 | 3.78 | 0.374 | air | asphere |
| 10 | -67.135 | 0.9 | 1.544 / 56 | element 4, asphere |
| 11 | -2.112 | 0.1 | air | asphere |
| 12 | 10.101 | 0.717 | 1.544 / 56 | element 5, asphere |
| 13 | 15.756 | 0.152 | air | asphere |
| 14 | infinity | 0.1 | air |  |
| 15 | 1.411 | 0.427 | 1.544 / 56 | element 6, asphere |
| 16 | 0.947 | 0.8 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.143 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.7875 | 1.363E-02 | -4.2755E-02 | 5.8431E-02 | -3.1987E-02 | -4.8458E-04 | 1.0551E-02 | 0 |
| 3 | -2.5155 | 1.323E-02 | 1.1695E-02 | -3.455E-02 | 1.9113E-02 | 4.8271E-03 | 8.331E-03 | 0 |
| 4 | -27.353 | -4.3632E-02 | -3.9973E-02 | 1.5447E-02 | -1.4536E-02 | -1.23E-02 | 1.6333E-02 | 0 |
| 5 | 1.7548 | -1.1037E-02 | 1.4505E-02 | -1.321E-02 | 1.6267E-03 | 2.4045E-03 | -3.3472E-04 | 0 |
| 8 | -20.868 | 1.0411E-02 | 3.141E-03 | -6.5062E-06 | -1.3839E-04 | -1.664E-05 | 5.5775E-06 | 0 |
| 9 | 0.21162 | 9.7257E-04 | 1.8995E-03 | 2.6684E-04 | -5.5576E-06 | -2.0597E-05 | -4.5191E-06 | 0 |
| 10 | 50 | 1.173E-02 | 6.374E-04 | 4.7003E-04 | 1.446E-04 | 9.0381E-06 | -9.6575E-06 | 0 |
| 11 | -2.0444 | 9.7136E-03 | 2.2403E-03 | -3.1361E-05 | 4.0269E-05 | 1.3392E-05 | 6.3801E-06 | 0 |
| 12 | 6.5371 | 1.4746E-02 | -9.1109E-04 | -1.2335E-04 | -1.9364E-05 | 3.5043E-08 | 1.3424E-06 | 0 |
| 13 | 43.364 | 1.724E-04 | -3.0224E-03 | 3.6607E-05 | -8.5538E-06 | -1.2851E-06 | 2.3409E-06 | 0 |
| 15 | -4.117 | -1.2635E-02 | -1.178E-02 | 1.7069E-04 | 3.3851E-04 | 2.0124E-05 | -6.0183E-06 | 1.4608E-09 |
| 16 | -2.728 | 2.2467E-03 | -1.9446E-02 | 5.5095E-03 | -5.646E-04 | -1.1856E-05 | 4.6583E-06 | -1.4873E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -36.14 | mm | 0.289 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.83 | mm | 0.0466 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.99 | mm | 0.0319 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 49.51 | mm | 0.396 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.86 | mm | 0.0629 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
