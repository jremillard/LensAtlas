# Miniature camera lens, 6 elements, 3.583 mm, f/2.2

- lens: US11106016B2/embodiment-2
- source: US11106016B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.583
- f_number: 2.2
- half_field_deg: 39.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising sixth lenses of -+++-+ refractive powers". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.583 mm at f/2.2, with a half field of 39.55 degrees.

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
- Half field: 39.545 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.818 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.332 | 0.046 | air | 2 in the patent, asphere |
| 4 | 1.543 | 0.51 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 9.04 | 0.142 | air | 4 in the patent, asphere |
| 6 | 2.412 | 0.243 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | 3.957 | 0.465 | air | 6 in the patent, asphere |
| 8 | -4.273 | 0.346 | 1.8 / 42.225 | 7 in the patent, element 4, asphere |
| 9 | -2.411 | 0.385 | air | 8 in the patent, asphere |
| 10 | -0.761 | 0.221 | 1.808 / 22.761 | 9 in the patent, element 5, asphere |
| 11 | -1.07 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.586 | 0.981 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.415 | 0.807 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.8033 | -1.0966E-01 | 4.7352E-02 | -7.5689E-02 | -1.9697E-02 | 5.747E-02 | 1.0596E-01 | -1.2444E-01 |
| 3 | -2.2065 | -1.2894E-01 | 2.0578E-01 | -2.3639E-01 | -2.5138E-01 | 3.9547E-01 | 4.7568E-01 | -5.6118E-01 |
| 4 | 0.84897 | -1.6228E-01 | 1.8039E-01 | -2.2712E-01 | -1.6484E-01 | 1.7753E-01 | 3.8404E-01 | -3.1347E-01 |
| 5 | -109.16 | -1.5828E-01 | 7.2965E-02 | -3.7663E-02 | 3.3978E-02 | -6.9011E-02 | -1.3514E-01 | 2.427E-01 |
| 6 | -2.4792 | -1.9006E-01 | -5.7367E-03 | -8.505E-02 | 9.0655E-02 | 4.1456E-02 | -2.4917E-01 | 1.8365E-01 |
| 7 | -0.56758 | -8.4365E-02 | -1.1434E-01 | -2.3683E-02 | 1.0912E-01 | -1.0202E-01 | -6.2946E-02 | 6.9147E-02 |
| 8 | 0 | -1.4625E-01 | -2.3242E-03 | -6.2399E-02 | -2.5768E-02 | 2.4512E-02 | 4.5088E-02 | -7.829E-04 |
| 9 | 3.1556 | -1.1591E-01 | 2.2822E-02 | 9.5673E-03 | -2.0257E-02 | 9.3299E-03 | 1.3107E-02 | 1.0229E-02 |
| 10 | -4.3376 | -7.9437E-02 | 4.8781E-03 | -2.3275E-02 | 1.135E-02 | 8.145E-03 | -7.6887E-03 | -3.8074E-04 |
| 11 | -4.6745 | 3.5298E-03 | -2.351E-02 | 3.1369E-03 | 1.2872E-03 | 2.581E-04 | 2.5252E-04 | -1.0955E-04 |
| 12 | -13.617 | -1.199E-01 | 1.8064E-02 | 3.9663E-04 | 1.1621E-04 | -2.9604E-05 | -1.7883E-05 | 2.9443E-06 |
| 13 | -5.8373 | -4.7577E-02 | 1.0019E-02 | -1.6781E-03 | 1.1782E-04 | -1.7347E-06 | -4.3289E-07 | 1.0361E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.583 | mm | 0.0143 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.545 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- The last aspheric surface is printed with A16 = 1.0361E-03, which cannot be traced; it is read as
  1.0361E-08 (exponent inferred, mantissa as printed).
