# Miniature camera lens, 6 elements, 5.42 mm, f/1.87

- lens: US11480771B2/embodiment-4
- source: US11480771B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.42
- f_number: 1.87
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +-+-+- refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.42 mm at f/1.87, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.643 | air | stop in the patent, stop |
| 2 | 1.86 | 0.9 | 1.5451 / 55.55 | 1 in the patent, element 1, asphere |
| 3 | 4.651 | 0.067 | air | 2 in the patent, asphere |
| 4 | 6.023 | 0.365 | 1.6676 / 19.44 | 3 in the patent, element 2, asphere |
| 5 | 3.849 | 0.357 | air | 4 in the patent, asphere |
| 6 | 11.209 | 0.384 | 1.582 / 32.64 | 5 in the patent, element 3, asphere |
| 7 | 16.595 | 0.362 | air | 6 in the patent, asphere |
| 8 | 14.482 | 0.32 | 1.6183 / 24.65 | 7 in the patent, element 4, asphere |
| 9 | 12.124 | 0.578 | air | 8 in the patent, asphere |
| 10 | 4.9 | 0.645 | 1.5427 / 54.68 | 9 in the patent, element 5, asphere |
| 11 | -7.35 | 0.458 | air | 10 in the patent, asphere |
| 12 | -5.114 | 0.48 | 1.5396 / 53.22 | 11 in the patent, element 6, asphere |
| 13 | 3.064 | 0.496 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.21 | 13 in the patent |
| 15 | infinity | 0.37 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30573 | -8.6627E-03 | 8.1125E-02 | -2.5611E-01 | 5.0167E-01 | -6.0163E-01 | 4.4557E-01 | -1.9863E-01 |
| 3 | -23.556 | -1.1551E-01 | 2.4582E-01 | -4.2118E-01 | 5.0327E-01 | -3.7269E-01 | 1.5345E-01 | -2.532E-02 |
| 4 | -44.734 | -1.4767E-01 | 3.5388E-01 | -7.029E-01 | 1.0606E+00 | -1.0751E+00 | 7.0535E-01 | -2.8756E-01 |
| 5 | -1.3498 | -1.0097E-01 | 4.8968E-01 | -1.6733E+00 | 4.0355E+00 | -6.2904E+00 | 6.2391E+00 | -3.794E+00 |
| 6 | 36.815 | -1.0031E-01 | 3.2407E-01 | -1.3844E+00 | 3.6209E+00 | -5.9616E+00 | 6.1538E+00 | -3.8598E+00 |
| 7 | -16.273 | -8.8148E-02 | 2.0549E-01 | -7.5186E-01 | 1.7209E+00 | -2.462E+00 | 2.1699E+00 | -1.1445E+00 |
| 8 | -60.332 | -1.404E-01 | 1.1146E-01 | -1.3139E-01 | 1.489E-01 | -1.4395E-01 | 9.507E-02 | -3.9412E-02 |
| 9 | 5.2481 | -1.4496E-01 | 1.0326E-01 | -9.5758E-02 | 8.425E-02 | -5.5707E-02 | 2.4491E-02 | -6.5172E-03 |
| 10 | 1.4509 | -2.8449E-02 | -1.225E-02 | 1.3209E-02 | -8.1802E-03 | 2.5748E-03 | -4.3383E-04 | 4.0129E-05 |
| 11 | -4.5467 | 2.0867E-02 | -2.8043E-02 | 2.2109E-02 | -1.076E-02 | 2.9855E-03 | -4.8087E-04 | 4.4764E-05 |
| 12 | -1.4974 | -1.4269E-01 | 7.6505E-02 | -2.2504E-02 | 4.4395E-03 | -5.921E-04 | 5.1892E-05 | -2.8346E-06 |
| 13 | -22.888 | -7.5695E-02 | 3.3114E-02 | -9.3655E-03 | 1.6223E-03 | -1.6146E-04 | 7.1121E-06 | 1.1532E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.8864E-02 | -5.1042E-03 |
| 3 | -2.5753E-03 | 1.0242E-03 |
| 4 | 6.6677E-02 | -6.8075E-03 |
| 5 | 1.2886E+00 | -1.8666E-01 |
| 6 | 1.3416E+00 | -1.974E-01 |
| 7 | 3.3046E-01 | -3.9966E-02 |
| 8 | 9.0665E-03 | -8.5207E-04 |
| 9 | 9.3943E-04 | -5.6207E-05 |
| 10 | -1.9153E-06 | 3.6397E-08 |
| 11 | -2.2386E-06 | 4.6596E-08 |
| 12 | 8.6817E-08 | -1.1299E-09 |
| 13 | -2.2495E-08 | 5.8814E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.42 | mm | 0.0217 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 4.649 | mm | 0.093 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 4.50745): the printed height may be that of the image sensor,
  or a rounded field angle.
