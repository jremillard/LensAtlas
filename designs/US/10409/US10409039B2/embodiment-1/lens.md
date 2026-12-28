# Miniature camera lens, 6 elements, 3.806 mm, f/2.1

- lens: US10409039B2/embodiment-1
- source: US10409039B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.806
- f_number: 2.1
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.806 mm at f/2.1, with a half field of
38.2 degrees.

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
- Half field: 38.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.131 | 0.24 | 1.7174 / 29.5 | 1 in the patent, element 1, asphere |
| 3 | 1.612 | 0.049 | air | 2 in the patent, asphere |
| 4 | 1.721 | 0.636 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -9.072 | 0.59 | air | 4 in the patent, asphere |
| 6 | -4.322 | 0.484 | 1.8211 / 24.06 | 5 in the patent, element 3, asphere |
| 7 | -59.289 | 0.141 | air | 6 in the patent, asphere |
| 8 | -2.484 | 0.595 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.496 | 0.035 | air | 8 in the patent, asphere |
| 10 | 3.639 | 0.566 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -8.083 | 0.698 | air | 10 in the patent, asphere |
| 12 | -1.882 | 0.24 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.635 | 0.215 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.5442 | 4.3145E-03 | -2.9674E-02 | -3.0781E-02 | 3.2125E-02 | 2.2896E-02 | -8.1072E-02 | 4.7152E-02 |
| 3 | -3.703 | 1.9806E-02 | -2.386E-02 | -7.5514E-02 | 9.3802E-02 | -4.6096E-02 | -1.6547E-02 | 2.0991E-02 |
| 4 | -3.1074 | 5.7199E-02 | 8.924E-03 | -3.5405E-02 | 3.3323E-02 | -2.0751E-03 | -2.921E-04 | -4.1155E-03 |
| 5 | 0 | -4.3306E-02 | 3.8316E-03 | 1.9812E-02 | -3.0282E-02 | 4.7073E-02 | -1.7668E-02 | -6.7661E-03 |
| 6 | 0 | -1.7439E-01 | 3.8161E-04 | 4.3854E-02 | -6.9827E-02 | 1.7153E-02 | 6.8317E-02 | -4.8853E-02 |
| 7 | 0 | -1.2601E-01 | 4.938E-02 | -1.1473E-02 | 3.7276E-03 | 2.3991E-03 | -1.5662E-03 | 1.5697E-04 |
| 8 | 1.6778 | 5.3894E-02 | -1.2123E-02 | 1.8575E-02 | 1.5252E-03 | -1.8608E-03 | -3.0911E-04 | 3.2277E-04 |
| 9 | -2.2795 | -5.3207E-02 | 7.519E-03 | 5.9094E-03 | -9.2201E-04 | 8.4571E-05 | 3.6253E-04 | -4.9227E-06 |
| 10 | 0 | -3.6804E-02 | 2.5454E-03 | 5.5294E-04 | -2.1239E-04 | -4.4286E-05 | 5.4068E-07 | -1.3281E-06 |
| 11 | 0 | 8.9761E-03 | 6.374E-04 | 2.6973E-04 | -1.2221E-04 | -4.0826E-05 | -1.5383E-06 | 1.3998E-06 |
| 12 | -3.8341 | -2.8604E-02 | 4.7927E-03 | 4.0743E-04 | -1.0976E-04 | -1.2644E-05 | -3.1918E-07 | 8.6504E-07 |
| 13 | 1.1207 | -3.0944E-02 | 1.8225E-03 | 8.7665E-05 | -1.8918E-05 | -4.4148E-06 | -9.8982E-08 | 7.1431E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.806 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.205 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
