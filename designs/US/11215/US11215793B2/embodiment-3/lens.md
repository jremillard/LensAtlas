# Wide-angle lens, 6 elements, 3.199 mm, f/2.4

- lens: US11215793B2/embodiment-3
- source: US11215793B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.199
- f_number: 2.4
- half_field_deg: 45.31
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.199 mm at f/2.4, with a half field of 45.31
degrees.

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
- Half field: 45.315 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop in the patent, stop |
| 2 | 3.005 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 4.334 | 0.035 | air | 2 in the patent, asphere |
| 4 | 3.504 | 0.36 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 9.654 | 0.133 | air | 4 in the patent, asphere |
| 6 | 1.701 | 0.26 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 1.948 | 0.307 | air | 6 in the patent, asphere |
| 8 | -6.365 | 0.445 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.759 | 0.209 | air | 8 in the patent, asphere |
| 10 | -0.813 | 0.376 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.643 | 0.058 | air | 10 in the patent, asphere |
| 12 | 1.008 | 0.905 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.2 | 0.932 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4572 | -7.9459E-02 | 9.5566E-02 | -8.3151E-01 | 9.535E-01 | 1.6513E+00 | -4.4607E+00 | 2.1448E+00 |
| 3 | 24.389 | 1.5594E-01 | -1.9664E-01 | -1.4889E+00 | -2.5774E-01 | 4.7925E+00 | -1.2286E+00 | -5.3207E+00 |
| 4 | 13.916 | 2.6443E-01 | -2.6396E-01 | -7.4358E-01 | -9.6653E-01 | 1.7427E+00 | 4.4204E+00 | -7.6103E+00 |
| 5 | -25.892 | -1.8506E-01 | 2.173E-01 | -2.9005E-01 | -9.3113E-02 | 8.7641E-02 | -2.4805E-01 | 5.1555E-01 |
| 6 | -5.0322 | -1.1571E-01 | -5.7374E-02 | -1.2887E-01 | 8.6681E-02 | 2.2414E-01 | 1.6429E-01 | -2.4036E-01 |
| 7 | 0.77898 | -7.2573E-02 | -1.4793E-01 | -9.8511E-03 | 1.1544E-01 | 1.9664E-02 | -4.3226E-02 | -1.1643E-02 |
| 8 | 3.2507 | -1.3201E-01 | 9.7128E-02 | 2.8009E-02 | -4.0212E-02 | -7.6914E-03 | 1.14E-01 | -1.1641E-01 |
| 9 | 1.4267 | -9.9891E-02 | 8.5699E-02 | 2.3374E-02 | 6.5464E-03 | 1.7434E-02 | 1.495E-02 | 8.8109E-03 |
| 10 | -5.6548 | -3.4299E-02 | -6.5081E-03 | 2.3423E-02 | -1.7278E-02 | -1.3378E-02 | -2.3086E-03 | 6.3503E-03 |
| 11 | -4.2224 | 6.075E-02 | -2.025E-02 | -2.1281E-03 | 8.4323E-04 | 3.4769E-04 | 9.7169E-05 | -5.7876E-05 |
| 12 | -6.416 | -7.527E-02 | 1.14E-02 | 1.4133E-04 | -4.6372E-05 | -5.7499E-06 | -1.6967E-06 | 2.9203E-07 |
| 13 | -4.0714 | -4.6115E-02 | 8.8213E-03 | -1.1546E-03 | 4.9854E-05 | 7.9318E-07 | 3.2618E-08 | 1.9956E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.199 | mm | 0.0128 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.315 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
