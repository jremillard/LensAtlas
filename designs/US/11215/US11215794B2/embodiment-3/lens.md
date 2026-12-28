# Miniature camera lens, 6 elements, 3.259 mm, f/2.2

- lens: US11215794B2/embodiment-3
- source: US11215794B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.259
- f_number: 2.2
- half_field_deg: 44.76
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.259 mm at f/2.2, with a half field of
44.76 degrees.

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
- Half field: 44.76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop in the patent, stop |
| 2 | 1.738 | 0.31 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 1.863 | 0.083 | air | 2 in the patent, asphere |
| 4 | 1.762 | 0.39 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 2.551 | 0.189 | air | 4 in the patent, asphere |
| 6 | 4.412 | 0.232 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 5.858 | 0.178 | air | 6 in the patent, asphere |
| 8 | 3.93 | 0.442 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -4.973 | 0.267 | air | 8 in the patent, asphere |
| 10 | -0.806 | 0.327 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.368 | 0.026 | air | 10 in the patent, asphere |
| 12 | 1.094 | 0.856 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.161 | 0.873 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.88574 | -1.0262E-01 | 3.2621E-02 | 4.3098E-01 | 6.8361E-01 | -8.879E+00 | 1.8841E+01 | -1.2197E+01 |
| 3 | -24.32 | -6.5967E-02 | -2.1582E-03 | -2.7525E-01 | 1.1937E+00 | 1.9263E+00 | -8.9198E+00 | 8.9323E+00 |
| 4 | -18.43 | -1.2753E-01 | -2.4217E-01 | 1.2269E-01 | 9.1138E-01 | -1.2654E-01 | -3.4014E+00 | 3.997E+00 |
| 5 | 0 | -1.5639E-01 | -1.7313E-01 | -2.8213E-02 | 3.6661E-01 | -3.0204E-01 | -9.5018E-01 | 8.6077E-01 |
| 6 | 11.211 | -6.6546E-02 | -4.7265E-02 | -4.7374E-02 | 1.8178E-02 | -7.7996E-02 | -1.9913E-01 | 1.2701E-01 |
| 7 | -13.612 | -7.7068E-02 | -1.8836E-02 | 3.8633E-02 | 2.8069E-03 | -9.8106E-02 | -2.1237E-02 | 8.5996E-02 |
| 8 | 1.2765 | -1.2E-01 | 2.9373E-02 | 5.8073E-03 | -4.2202E-02 | -1.5493E-02 | 8.2964E-02 | -5.108E-02 |
| 9 | -5.153 | -1.155E-01 | 4.8814E-02 | 1.5989E-02 | -8.5999E-04 | 2.6877E-03 | -2.2092E-04 | -4.6483E-03 |
| 10 | -6.5335 | -2.743E-02 | -7.6684E-03 | 1.0014E-02 | 4.3486E-03 | -2.1129E-03 | -1.2461E-03 | -2.3639E-04 |
| 11 | -11.336 | 5.0593E-02 | -1.6237E-02 | -9.9433E-04 | 4.19E-04 | 2.2843E-04 | 7.2295E-05 | -2.7679E-05 |
| 12 | -5.3209 | -7.6139E-02 | 1.075E-02 | 1.628E-04 | -3.8824E-05 | -4.8753E-06 | -2.0846E-06 | 3.1207E-07 |
| 13 | -4.5874 | -4.1927E-02 | 7.3721E-03 | -9.747E-04 | 4.7035E-05 | -9.8375E-07 | -4.7147E-08 | 1.6943E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.259 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.76 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
