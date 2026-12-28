# Miniature camera lens, 6 elements, 3.297 mm, f/2.21

- lens: US11460663B2/embodiment-1
- source: US11460663B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.297
- f_number: 2.21
- half_field_deg: 44.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.297 mm at f/2.21, with a half field
of 44.38 degrees.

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
- Half field: 44.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.075 | air | stop in the patent, stop |
| 2 | 2.691 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.481 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.908 | 0.379 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 8.891 | 0.224 | air | 4 in the patent, asphere |
| 6 | -4.504 | 0.22 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -4.531 | 0.302 | air | 6 in the patent, asphere |
| 8 | -2.88 | 0.416 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.87 | 0.206 | air | 8 in the patent, asphere |
| 10 | -0.799 | 0.273 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.22 | 0.044 | air | 10 in the patent, asphere |
| 12 | 1.146 | 0.892 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.193 | 0.992 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.0837 | -1.7702E-02 | 1.0854E-01 | 2.7953E-01 | -1.0267E+00 | -1.2663E+00 | 6.6233E+00 | -5.6645E+00 |
| 3 | 16.343 | 1.3012E-01 | 2.5171E-01 | -8.5926E-01 | -4.9229E-01 | 1.6696E+00 | 5.3213E+00 | -1.3663E+01 |
| 4 | 1.7924 | 1.0946E-01 | -7.2541E-02 | -5.2493E-01 | -5.4097E-01 | 1.4694E+00 | 3.4346E+00 | -1.3045E+01 |
| 5 | -47.828 | -1.2813E-01 | -2.3021E-01 | -1.5696E-01 | 3.7193E-01 | 5.7988E-03 | -3.9092E+00 | 5.4055E+00 |
| 6 | 2.8482 | -1.3501E-01 | -1.1075E-01 | 4.8914E-02 | 4.2285E-01 | 5.9007E-01 | 1.2767E+00 | -1.9472E+00 |
| 7 | 5.6131 | -4.0761E-02 | -2.9953E-02 | 2.0512E-01 | 1.9275E-01 | -2.6581E-01 | 6.0391E-01 | -1.6028E-01 |
| 8 | -3.6777 | -1.3104E-01 | 7.6169E-02 | -2.3262E-02 | -4.0352E-02 | 2.8645E-02 | 1.4532E-01 | -2.0328E-01 |
| 9 | 1.3197 | -9.7756E-02 | 5.3622E-02 | 2.2143E-02 | 2.2468E-03 | 1.9141E-03 | -2.7422E-03 | -4.3173E-04 |
| 10 | -5.8721 | -6.9399E-02 | -2.3749E-02 | -4.4376E-03 | -4.0307E-03 | -6.7442E-03 | -2.3619E-03 | -2.939E-03 |
| 11 | -5.1457 | 1.8616E-02 | -2.6319E-02 | -1.3597E-03 | 9.1307E-04 | 5.8406E-04 | 2.4644E-04 | -8.0971E-06 |
| 12 | -8.7728 | -7.4511E-02 | 1.1184E-02 | 1.4109E-04 | -4.6329E-05 | -5.1691E-06 | -2.031E-06 | 3.3132E-07 |
| 13 | -5.0473 | -4.1075E-02 | 7.1134E-03 | -1.0232E-03 | 5.204E-05 | -1.4105E-07 | -4.1703E-08 | 8.3734E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.297 | mm | 0.0132 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.38 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
