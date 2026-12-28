# Miniature camera lens, 6 elements, 4.198 mm, f/1.9

- lens: US10795130B2/embodiment-3
- source: US10795130B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.198
- f_number: 1.9
- half_field_deg: 39.92
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.198 mm at f/1.9, with a half field of
39.92 degrees.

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
- Half field: 39.92 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.192 | air | stop in the patent, stop |
| 2 | 2.59 | 0.324 | 1.9719 / 30 | 1 in the patent, element 1, asphere |
| 3 | 2.762 | 0.051 | air | 2 in the patent, asphere |
| 4 | 3.489 | 0.521 | 1.6073 / 70 | 3 in the patent, element 2, asphere |
| 5 | 20.846 | 0.038 | air | 4 in the patent, asphere |
| 6 | 6.018 | 0.469 | 1.7087 / 23.31 | 5 in the patent, element 3, asphere |
| 7 | 3.079 | 0.198 | air | 6 in the patent, asphere |
| 8 | 6.83 | 0.352 | 1.6861 / 70 | 7 in the patent, element 4, asphere |
| 9 | -26.276 | 0.522 | air | 8 in the patent, asphere |
| 10 | -3.156 | 0.254 | 1.5721 / 40 | 9 in the patent, element 5, asphere |
| 11 | -7.791 | 0.327 | air | 10 in the patent, asphere |
| 12 | 1.176 | 0.87 | 1.5729 / 54.53 | 11 in the patent, element 6, asphere |
| 13 | 1.157247 | 0.644 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.64 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4497 | -1.3047045E-02 | 4.392697E-03 | -1.3740287E-02 | 1.416535E-02 | -9.82488E-03 | 3.994769E-03 | -9.16566E-04 |
| 3 | 3.2375 | -2.6447871E-02 | -4.7561772E-02 | 3.644208E-02 | 3.760569E-03 | -1.5016975E-02 | 3.06664E-03 | -1.11801E-03 |
| 4 | 5.3512 | 2.0047575E-02 | -4.2082317E-02 | 4.65405E-04 | 4.3259206E-02 | -2.2745223E-02 | -3.74604E-04 | -7.28711E-04 |
| 5 | 242.29 | -2.5331207E-02 | 5.308792E-03 | -1.2023667E-01 | 7.9930629E-02 | 1.648271E-02 | -1.4858375E-02 | -3.93874E-04 |
| 6 | 18.175 | -1.0501715E-01 | 1.0160363E-02 | -3.9618901E-02 | -3.4682646E-02 | 8.5886388E-02 | -3.0930306E-02 | 8.60372E-04 |
| 7 | -24.416 | 6.63761E-04 | 3.5287739E-02 | -1.4655397E-01 | 1.9746275E-01 | -1.2650644E-01 | 3.2580052E-02 | -1.116377E-03 |
| 8 | -101.06 | -2.5402862E-02 | -5.230854E-03 | 6.8701669E-02 | -6.0287004E-02 | -2.289212E-03 | 2.6561733E-02 | -1.0518298E-02 |
| 9 | 5.4202 | -1.1561624E-02 | -7.3364736E-02 | 1.2873958E-01 | -9.6625278E-02 | 4.1548075E-02 | -7.573897E-03 | -2.88794E-04 |
| 10 | -38.168 | 9.3407949E-02 | -2.9740442E-01 | 3.9736016E-01 | -4.3635572E-01 | 3.0544698E-01 | -1.1617745E-01 | 1.7834403E-02 |
| 11 | 11.469 | -1.4311083E-01 | 2.105844E-01 | -2.6184248E-01 | 1.7487262E-01 | -6.5061666E-02 | 1.27E-02 | -9.6E-04 |
| 12 | -4.9394 | -1.4311083E-01 | 2.8841457E-02 | -3.562479E-03 | 3.21474E-05 | 4.5E-05 | 2.58E-06 | -1.01E-06 |
| 13 | -3.7839 | -1.2079599E-01 | 1.7486438E-02 | -2.70374E-03 | 1.7721E-04 | 2.19E-06 | -7.36E-07 | 1.61E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.198 | mm | 0.0168 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.92 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.20531): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
