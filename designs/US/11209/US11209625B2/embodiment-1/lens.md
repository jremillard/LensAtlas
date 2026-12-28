# Miniature camera lens, 6 elements, 3.323 mm, f/2.15

- lens: US11209625B2/embodiment-1
- source: US11209625B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.323
- f_number: 2.15
- half_field_deg: 44.46
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.323 mm at f/2.15, with a half field
of 44.46 degrees.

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
- Half field: 44.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 2.108 | 0.384 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 24.325 | 0.113 | air | 2 in the patent, asphere |
| 4 | -25.67 | 0.283 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -31.801 | 0.112 | air | 4 in the patent, asphere |
| 6 | 10.467 | 0.249 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 6.275 | 0.317 | air | 6 in the patent, asphere |
| 8 | -3.822 | 0.385 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.944 | 0.271 | air | 8 in the patent, asphere |
| 10 | -0.787 | 0.236 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.072 | 0.049 | air | 10 in the patent, asphere |
| 12 | 1.095 | 0.868 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.046 | 1.022 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.2268 | -6.2135E-02 | -9.9155E-02 | 2.9263E-01 | -5.2343E-01 | -4.9169E-01 | 2.195E+00 | -1.6923E+00 |
| 3 | -55.922 | -6.74E-02 | 3.9919E-02 | -4.4792E-02 | -9.9695E-02 | -2.6571E-01 | 1.2579E+00 | -1.3602E+00 |
| 4 | 990.81 | -3.2493E-03 | 4.1162E-02 | 6.5509E-02 | -3.1583E-01 | -6.8657E-01 | 2.5209E+00 | -2.471E+00 |
| 5 | -109.97 | -6.4722E-02 | -7.3768E-02 | -5.0896E-02 | 2.2418E-02 | -1.8967E-01 | 3E-01 | -2.833E-01 |
| 6 | 118.59 | -1.595E-01 | -1.3573E-01 | -8.6929E-02 | 1.6662E-01 | 1.7239E-01 | -4.9742E-02 | -1.0406E-01 |
| 7 | -1.5977 | -5.5539E-02 | -9.3197E-02 | -1.253E-02 | 7.4713E-02 | 3.5564E-02 | -5.0846E-02 | 2.1522E-02 |
| 8 | -6.4092 | -1.1016E-01 | 2.747E-02 | -9.2149E-03 | -4.7411E-02 | -2.3578E-02 | 7.7276E-02 | -1.5332E-02 |
| 9 | 1.4373 | -1.0848E-01 | 5.3738E-02 | 1.6952E-02 | 4.9251E-03 | 1.2287E-02 | 7.9236E-03 | -1.7828E-03 |
| 10 | -5.7654 | -1.1559E-02 | 3.9053E-03 | 1.1519E-02 | -1.085E-03 | -3.7009E-03 | -1.8479E-03 | 1.0928E-03 |
| 11 | -4.0925 | 5.0996E-02 | -1.3955E-02 | -8.3209E-04 | 5.0822E-04 | 2.8156E-04 | 1.5252E-05 | -6.0156E-05 |
| 12 | -8.1848 | -6.8953E-02 | 1.0656E-02 | 1.1133E-04 | -4.4858E-05 | -5.5942E-06 | -2.0421E-06 | 3.1272E-07 |
| 13 | -4.6868 | -3.7693E-02 | 7.0893E-03 | -9.3967E-04 | 5.0141E-05 | -6.151E-07 | -5.7937E-08 | 4.5263E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.323 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.46 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
