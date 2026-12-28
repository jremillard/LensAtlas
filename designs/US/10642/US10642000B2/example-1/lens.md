# Wide-angle lens, 6 elements, 2.315 mm, f/2.28

- lens: US10642000B2/example-1
- source: US10642000B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.315
- f_number: 2.28
- half_field_deg: 59.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 2.315 mm at f/2.28, with a half
field of 59.95 degrees.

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
- Half field: 59.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.55999 | 0.435 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 5.06448 | 0.364 | air | asphere |
| 3 | -7.86308 | 0.375 | 1.5439 / 55.95 | element 2, asphere |
| 4 | -3.9709 | -0.01 | air | asphere |
| 5 | infinity | 0.081 | air | stop in the patent, stop |
| 6 | -28.56217 | 0.505 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -3.00781 | 0.076 | air | 6 in the patent, asphere |
| 8 | 3.08901 | 0.27 | 1.6448 / 22.44 | 7 in the patent, element 4, asphere |
| 9 | 2.46578 | 0.117 | air | 8 in the patent, asphere |
| 10 | -11.51651 | 1.324 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -0.79018 | 0.075 | air | 10 in the patent, asphere |
| 12 | 2.50629 | 0.546 | 1.615 / 25.92 | 11 in the patent, element 6, asphere |
| 13 | 0.71046 | 0.69 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.438 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 195.34 | 1.1703E-01 | -3.0807E-02 | -1.8026E-03 | 1.3708E-02 | -1.4536E-02 | 6.7842E-03 | -1.4794E-03 |
| 2 | 20.751 | 1.7303E-01 | 7.1594E-02 | -3.5572E-01 | 5.0294E-01 | -4.6825E-01 | 1.0361E-01 | 4.4635E-02 |
| 3 | 13.912 | 4.1401E-03 | -6.7636E-02 | 1.6852E-02 | 7.1133E-02 | 8.1643E-02 | 8.014E-02 | -2.1052E-01 |
| 4 | -33.195 | -1.1068E-02 | 4.1834E-02 | -2.1737E-01 | -2.3331E-01 | 4.0562E+00 | 1.6251E+01 | -5.0783E+01 |
| 6 | 0 | -1.7979E-02 | -2.4573E-01 | 9.3526E-02 | 2.5465E-01 | -6.0456E-01 | -9.9008E-01 | 8.5028E+00 |
| 7 | 6.6046 | -6.0387E-01 | 1.2562E+00 | -2.6378E+00 | 2.9638E+00 | -1.4909E+00 | 7.3614E-03 | 2.8555E-01 |
| 8 | 4.9923 | -7.0608E-01 | 1.0075E+00 | -1.8175E+00 | 2.1228E+00 | -1.082E+00 | 1.8807E-01 | -7.1782E-02 |
| 9 | -13.321 | -5.3607E-02 | -1.6023E-01 | 4.2929E-01 | -5.3723E-01 | 3.1692E-01 | -6.8392E-02 | -2.9793E-03 |
| 10 | 36.519 | 1.384E-01 | -1.9504E-01 | 3.1499E-01 | -3.621E-01 | 2.0636E-01 | -4.3893E-02 | 2.538E-04 |
| 11 | -1.932 | 8.0324E-02 | -2.8161E-01 | 3.181E-01 | -2.1616E-01 | 8.4989E-02 | -1.3626E-02 | 3.1853E-04 |
| 12 | -47.58 | -2.9274E-02 | -1.8714E-01 | 1.9924E-01 | -1.1268E-01 | 3.356E-02 | -4.9177E-03 | 3.2755E-04 |
| 13 | -4.2258 | -1.0722E-01 | 3.9764E-02 | -6.9382E-03 | -1.1952E-03 | 7.6503E-04 | -1.3206E-04 | 8.1504E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.315 | mm | 0.00926 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.7 | mm | 0.102 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.265 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.138 | mm | 0.0491 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.834 | mm | 0.183 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.823 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.95 deg | 2.946 | mm | 0.0589 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
