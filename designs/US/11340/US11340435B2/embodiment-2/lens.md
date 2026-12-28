# Miniature camera lens, 6 elements, 3.455 mm, f/1.8

- lens: US11340435B2/embodiment-2
- source: US11340435B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.455
- f_number: 1.8
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.455 mm at f/1.8, with a half field of 41.8 degrees.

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
- Half field: 41.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.288 | air | stop in the patent, stop |
| 2 | 1.808 | 0.436 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.336 | 0.065 | air | 2 in the patent, asphere |
| 4 | 2.149 | 0.312 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.018 | 0.327 | air | 4 in the patent, asphere |
| 6 | 12.555 | 0.526 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -23.216 | 0.159 | air | 6 in the patent, asphere |
| 8 | 5.492 | 0.251 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 2.567 | 0.112 | air | 8 in the patent, asphere |
| 10 | 9.635 | 1.115 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.047 | 0.262 | air | 10 in the patent, asphere |
| 12 | -21.535 | 0.499 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.054 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.163 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.71389 | -6.3376E-03 | 4.0467E-03 | 2.0703E-02 | -3.3161E-02 | 2.4735E-02 | 0 | 0 |
| 3 | -22.864 | -1.9393E-01 | 4.0853E-01 | -4.6926E-01 | 3.3582E-01 | -1.0736E-01 | 0 | 0 |
| 4 | 1.069 | -3.3179E-01 | 3.386E-01 | -1.8773E-01 | -9.2459E-02 | 1.9845E-01 | -1.0088E-01 | 0 |
| 5 | -0.063308 | -1.0314E-01 | 5.9634E-03 | 2.4112E-01 | -4.3646E-01 | 3.4217E-01 | -1.1057E-01 | 0 |
| 6 | 87.286 | -3.7634E-02 | -3.3297E-02 | -3.6396E-02 | 7.0523E-02 | -7.9404E-02 | 0 | 0 |
| 7 | -90 | -4.8554E-02 | -2.0894E-01 | 5.2883E-01 | -1.0215E+00 | 1.0824E+00 | -6.1054E-01 | 1.4392E-01 |
| 8 | 9.371 | -2.276E-01 | -1.0426E-01 | 3.4076E-01 | -5.6653E-01 | 4.1732E-01 | -1.0328E-01 | 0 |
| 9 | -14.33 | -1.3169E-01 | 2.0936E-02 | 2.3806E-02 | -6.5225E-02 | 5.1693E-02 | -1.5392E-02 | 1.4839E-03 |
| 10 | -90 | -4.1074E-02 | 3.24E-02 | -3.8538E-02 | 2.4016E-02 | -6.7491E-03 | 7.0237E-04 | 0 |
| 11 | -4.8776 | -2.1135E-01 | 2.4458E-01 | -2.2923E-01 | 1.4106E-01 | -4.6875E-02 | 7.7973E-03 | -5.152E-04 |
| 12 | 36.849 | -1.5056E-01 | 6.7924E-02 | -2.3336E-02 | 7.4674E-03 | -1.5345E-03 | 1.6374E-04 | -6.9635E-06 |
| 13 | -5.2616 | -7.6854E-02 | 3.5787E-02 | -1.1632E-02 | 2.3934E-03 | -3.0435E-04 | 2.166E-05 | -6.5168E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.455 | mm | 0.0138 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.8 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
