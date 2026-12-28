# Miniature camera lens, 6 elements, 3.798 mm, f/2.1

- lens: US10409040B2/embodiment-3
- source: US10409040B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.798
- f_number: 2.1
- half_field_deg: 38.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.798 mm at f/2.1, with a half field of
38.24 degrees.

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
- Half field: 38.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.948 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.223 | 0.049 | air | 2 in the patent, asphere |
| 4 | 1.316 | 0.578 | 1.5533 / 71.68 | 3 in the patent, element 2, asphere |
| 5 | -71.123 | 0.521 | air | 4 in the patent, asphere |
| 6 | 4.277 | 0.24 | 1.651 / 21.51 | 5 in the patent, element 3, asphere |
| 7 | 3.211 | 0.394 | air | 6 in the patent, asphere |
| 8 | -2.062 | 0.3 | 1.8513 / 40.1 | 7 in the patent, element 4, asphere |
| 9 | -1.669 | 0.03 | air | 8 in the patent, asphere |
| 10 | 2.58 | 0.398 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | 3.389 | 0.718 | air | 10 in the patent, asphere |
| 12 | -6.826 | 0.3 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 2.907 | 0.169 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -13.864 | 4.537E-02 | -1.028E-01 | -2.4314E-03 | 1.0306E-01 | -5.0436E-02 | -6.7682E-02 | 5.7544E-02 |
| 3 | -6.6502 | -3.3899E-02 | 1.3145E-02 | -7.1451E-02 | 6.9944E-02 | -1.9857E-02 | -2.2431E-02 | 2.9779E-02 |
| 4 | -5.9731 | 3.5477E-02 | 5.2551E-02 | -5.137E-02 | 5.3666E-04 | 7.2391E-03 | 1.3254E-02 | -1.2771E-02 |
| 5 | 0 | -3.8771E-02 | 1.9919E-02 | 1.4537E-02 | -3.3866E-02 | 4.0407E-03 | -8.3297E-03 | 2.9134E-03 |
| 6 | 0 | -2.0079E-01 | 6.9203E-03 | 4.9861E-02 | -3.8136E-02 | 8.4982E-03 | 3.3331E-02 | -2.4794E-02 |
| 7 | 0 | -1.7358E-01 | 1.5773E-02 | -1.2341E-02 | 1.3134E-02 | 7.9337E-03 | 1.6644E-03 | -1.2684E-03 |
| 8 | 1.623 | 1.6391E-01 | -5.0185E-02 | -4.7733E-03 | -1.5175E-03 | 4.9965E-03 | 3.8444E-03 | -1.3449E-03 |
| 9 | -3.5138 | 1.9334E-02 | 1.605E-02 | -3.9887E-03 | -3.5117E-03 | 9.0509E-04 | 7.4778E-04 | -4.3111E-04 |
| 10 | 0 | -7.3902E-02 | 1.2366E-02 | -3.7568E-03 | -3.2131E-04 | 2.2973E-04 | -9.0097E-06 | -1.4123E-05 |
| 11 | 0 | -3.5519E-02 | 3.9982E-03 | -8.7719E-04 | 1.5767E-04 | 1.3808E-05 | -7.2138E-06 | -3.3723E-09 |
| 12 | 7.2583 | -8.5458E-02 | 2.492E-02 | 9.9501E-04 | -4.3134E-04 | -4.2577E-05 | -1.5332E-06 | 1.4865E-06 |
| 13 | -18.822 | -5.4151E-02 | 9.124E-03 | -7.5261E-04 | -4.5774E-05 | 1.715E-06 | 2.0186E-07 | 8.2404E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.798 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.24 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
