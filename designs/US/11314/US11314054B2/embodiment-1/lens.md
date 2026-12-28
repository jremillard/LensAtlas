# Miniature camera lens, 6 elements, 3.801 mm, f/2.02

- lens: US11314054B2/embodiment-1
- source: US11314054B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.801
- f_number: 2.02
- half_field_deg: 41.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.801 mm at f/2.02, with a half field
of 41.39 degrees.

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
- Half field: 41.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.191 | 0.487 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | -17.599 | 0.057 | air | 2 in the patent, asphere |
| 4 | -24.454 | 0.405 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -15.592 | 0.104 | air | 4 in the patent, asphere |
| 6 | 3.54 | 0.215 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.055 | 0.353 | air | 6 in the patent, asphere |
| 8 | 24.384 | 0.302 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 8.338 | 0.284 | air | 8 in the patent, asphere |
| 10 | -8.213 | 0.671 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.165 | 0.511 | air | 10 in the patent, asphere |
| 12 | -9.627 | 0.403 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.492 | 0.747 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.099128 | -3.9662E-02 | -1.0952E-01 | 7.7256E-02 | 1.1012E-01 | -5.9173E-01 | 6.945E-01 | -2.6344E-01 |
| 3 | 0 | -7.0531E-02 | 3.8747E-03 | -3.0525E-02 | 2.9698E-02 | -1.4265E-02 | 0 | 0 |
| 4 | 0 | 6.2793E-02 | 4.845E-02 | 2.783E-03 | 1.2494E-02 | 1.6331E-03 | -2.6115E-02 | 1.2915E-02 |
| 5 | 0 | 4.8229E-02 | -3.7469E-02 | 2.3385E-02 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.5271E-01 | -2.5888E-04 | 8.0159E-03 | 7.1128E-03 | 6.8933E-03 | 2.1722E-02 | -1.7354E-02 |
| 7 | -8.8526 | -1.1444E-02 | -2.2294E-02 | 4.3178E-02 | -7.5468E-03 | -3.2594E-03 | 6.3846E-03 | -5.3727E-04 |
| 8 | 0 | -1.5472E-01 | 8.0784E-02 | 4.6223E-03 | -2.3521E-02 | -8.0011E-03 | 1.7029E-02 | -6.8145E-03 |
| 9 | 0 | -1.6945E-01 | 4.7499E-02 | 1.6571E-03 | -4.5327E-03 | -2.7988E-03 | 1.49E-03 | 3.272E-04 |
| 10 | -70.934 | -5.6604E-02 | -3.664E-02 | 1.8979E-02 | 2.3806E-04 | -3.8851E-03 | -1.6816E-04 | 6.7823E-04 |
| 11 | -3.3616 | -6.0638E-02 | 1.974E-02 | -2.5857E-03 | -1.3509E-03 | 5.5473E-04 | 3.711E-04 | -1.3403E-04 |
| 12 | 0 | -3.4226E-02 | 8.2288E-03 | -6.6255E-04 | 3.0662E-05 | -1.2719E-06 | -9.475E-08 | 1.3314E-08 |
| 13 | -7.725 | -3.2602E-02 | 5.8697E-03 | -7.7995E-04 | 3.6465E-05 | -1.8673E-07 | -7.2413E-08 | 1.1079E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.801 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.39 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.40154): the printed height may be that of the image sensor,
  or a rounded field angle.
