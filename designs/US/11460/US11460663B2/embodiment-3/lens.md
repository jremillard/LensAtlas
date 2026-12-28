# Miniature camera lens, 6 elements, 3.23 mm, f/2.1

- lens: US11460663B2/embodiment-3
- source: US11460663B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: 2.1
- half_field_deg: 44.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.23 mm at f/2.1, with a half field of
44.94 degrees.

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
- Half field: 44.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.075 | air | stop in the patent, stop |
| 2 | 2.61 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 3.918 | 0.03 | air | 2 in the patent, asphere |
| 4 | 2.018 | 0.392 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 7.597 | 0.2 | air | 4 in the patent, asphere |
| 6 | -10.325 | 0.22 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -9.828 | 0.296 | air | 6 in the patent, asphere |
| 8 | -2.796 | 0.44 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.792 | 0.172 | air | 8 in the patent, asphere |
| 10 | -0.818 | 0.281 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.268 | 0.05 | air | 10 in the patent, asphere |
| 12 | 1.145 | 0.897 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.198 | 0.946 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.6672 | -1.1301E-02 | 1.3049E-01 | 1.0129E-01 | -1.0014E+00 | -8.9338E-01 | 6.4544E+00 | -5.8529E+00 |
| 3 | 24.348 | 3.456E-01 | -1.5977E-01 | -9.3044E-01 | 2.2731E-03 | 1.9586E+00 | 4.2793E+00 | -1.2921E+01 |
| 4 | 5.8694 | 2.6697E-01 | -4.4323E-01 | -9.2732E-01 | 3.436E-01 | 2.122E+00 | 1.5145E+00 | -1.4211E+01 |
| 5 | 55.863 | -1.3305E-01 | -3.2608E-01 | 8.7853E-02 | 1.8028E-01 | -5.1763E-01 | -3.9332E+00 | 6.3563E+00 |
| 6 | 175.64 | -1.3083E-01 | -1.2624E-01 | -3.5819E-02 | 2.7242E-01 | 6.8033E-01 | 2.1395E+00 | -1.9506E+00 |
| 7 | -96.672 | -5.4987E-02 | -8.1534E-02 | 1.8118E-01 | 2.7275E-01 | -2.899E-01 | 2.6904E-01 | 6.152E-01 |
| 8 | -3.7952 | -1.2608E-01 | 9.0478E-02 | -5.055E-02 | -6.0657E-02 | 3.5614E-02 | 1.6061E-01 | -2.1969E-01 |
| 9 | 1.3053 | -9.7155E-02 | 7.3838E-02 | 1.904E-02 | -5.8416E-03 | -2.0158E-03 | -5.4307E-03 | 4.8665E-03 |
| 10 | -5.8522 | -8.2729E-02 | -4.0506E-02 | -2.7565E-03 | -3.1147E-03 | -1.1415E-02 | -6.9225E-03 | -3.8293E-03 |
| 11 | -5.12 | 9.4511E-03 | -3.2753E-02 | -2.1688E-03 | 1.3061E-03 | 1.0742E-03 | 3.6251E-04 | -5.5945E-05 |
| 12 | -8.4295 | -7.4664E-02 | 1.115E-02 | 1.3363E-04 | -4.5552E-05 | -5.0275E-06 | -2.0163E-06 | 3.2861E-07 |
| 13 | -4.7535 | -4.2799E-02 | 7.5426E-03 | -1.0492E-03 | 5.0281E-05 | -1.066E-07 | -4.318E-08 | 1.0652E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.0129 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.94 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
