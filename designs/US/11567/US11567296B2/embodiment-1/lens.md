# Miniature camera lens, 4 elements, 2.712 mm, f/2.01

- lens: US11567296B2/embodiment-1
- source: US11567296B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.712
- f_number: 2.01
- half_field_deg: 39.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.712 mm at f/2.01, with a half field of
39.65 degrees.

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
- Half field: 39.65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop in the patent, stop |
| 2 | 1.502 | 0.547 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 10.851 | 0.334 | air | 2 in the patent, asphere |
| 4 | -4.44 | 0.381 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 8.928 | 0.145 | air | 4 in the patent, asphere |
| 6 | -8.961 | 0.755 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.664 | 0.042 | air | 6 in the patent, asphere |
| 8 | 3.165 | 0.412 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | 0.6 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.524 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.6594 | 9.5143E-02 | 1.2954E-01 | -1.5598E+00 | 7.1079E+00 | -2.0198E+01 | 3.0342E+01 | -1.8976E+01 |
| 3 | -28.056 | -1.4988E-01 | 1.8271E-01 | -2.4549E+00 | 9.1704E+00 | -2.1198E+01 | 2.6958E+01 | -1.4557E+01 |
| 4 | 27.852 | -3.9007E-01 | 4.3337E-01 | -3.2543E+00 | 1.1956E+01 | -2.9063E+01 | 4.3445E+01 | -2.5698E+01 |
| 5 | -104.03 | -2.213E-01 | 2.9877E-01 | -8.2603E-01 | 1.689E+00 | -2.6098E+00 | 2.6008E+00 | -1.0074E+00 |
| 6 | 12.675 | 4.4841E-02 | -1.0559E-01 | 5.1989E-01 | -1.067E+00 | 1.1297E+00 | -5.8503E-01 | 1.1444E-01 |
| 7 | -4.022 | -4.249E-01 | 1.0083E+00 | -1.9183E+00 | 2.4925E+00 | -1.7054E+00 | 5.6881E-01 | -7.4331E-02 |
| 8 | -106.77 | -1.648E-01 | -1.2214E-02 | 9.4858E-02 | -5.5035E-02 | 1.5801E-02 | -2.5123E-03 | 1.4274E-04 |
| 9 | -4.9594 | -1.7531E-01 | 1.2556E-01 | -7.4367E-02 | 3.0343E-02 | -7.8928E-03 | 1.1667E-03 | -7.5298E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.712 | mm | 0.0108 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.65 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
