# Miniature camera lens, 6 elements, 3.915 mm, f/2

- lens: US11209622B2/embodiment-1
- source: US11209622B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.915
- f_number: 2
- half_field_deg: 39.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.915 mm at f/2, with a half field of
39.55 degrees.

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
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 2.194 | 0.22 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.445 | 0.03 | air | 2 in the patent, asphere |
| 4 | 3.38 | 0.661 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.374 | 0.189 | air | 4 in the patent, asphere |
| 6 | 70.065 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 3.122 | 0.39 | air | 6 in the patent, asphere |
| 8 | 3.753 | 0.376 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 5.237 | 0.439 | air | 8 in the patent, asphere |
| 10 | -26.978 | 0.562 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.332 | 0.399 | air | 10 in the patent, asphere |
| 12 | -4.705 | 0.4 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.596 | 0.789 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.7448 | -2.6723E-02 | -3.4628E-02 | 1.5026E-03 | -1.1407E-02 | -6.2987E-03 | 2.9286E-02 | -1.3912E-02 |
| 3 | -3.6488 | -3.2785E-02 | -1.1534E-02 | -3.53E-03 | -1.3706E-03 | 4.2785E-03 | 3.1994E-03 | -3.0184E-03 |
| 4 | 0.32128 | -6.5717E-03 | 2.7435E-02 | -2.4626E-03 | -5.0912E-04 | -5.3996E-03 | -3.3292E-03 | 2.5007E-03 |
| 5 | -0.21989 | 3.1799E-03 | -2.6165E-02 | 6.9361E-03 | 8.1343E-04 | -8.2821E-04 | -8.9568E-04 | 4.069E-04 |
| 6 | 0 | -3.9652E-02 | -4.8667E-03 | 8.3154E-03 | 6.1447E-03 | 1.5435E-03 | -4.6253E-04 | -3.1205E-04 |
| 7 | -10.281 | -9.1283E-03 | 2.7142E-03 | 1.0525E-02 | 2.0051E-04 | -4.9481E-04 | 4.1269E-04 | 5.9578E-04 |
| 8 | 0 | -4.1627E-02 | 8.2175E-03 | 5.3546E-04 | -3.905E-04 | -1.4011E-04 | -2.0646E-05 | 5.6905E-06 |
| 9 | 0 | -4.8708E-02 | 1.2053E-03 | 9.1561E-04 | 2.1338E-04 | -4.6819E-05 | -1.0932E-05 | 5.8782E-06 |
| 10 | 0 | -3.0811E-02 | -4.6146E-03 | -1.0434E-03 | -5.3731E-04 | -2.9108E-05 | 3.793E-05 | 3.0076E-05 |
| 11 | -4.0493 | -2.2001E-02 | 8.9862E-03 | 9.4636E-04 | -8.1094E-05 | -2.3126E-05 | -6.5038E-06 | -7.3933E-07 |
| 12 | 0 | -1.7699E-02 | 2.4586E-03 | 1.9932E-04 | 1.9256E-05 | -4.772E-07 | -4.1032E-07 | -7.0829E-08 |
| 13 | -9.0955 | -2.4942E-02 | 2.6463E-03 | -2.6961E-04 | -4.1365E-06 | 7.261E-07 | 7.7563E-08 | -4.1554E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.915 | mm | 0.0157 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.545 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
