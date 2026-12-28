# Miniature camera lens, 6 elements, 3.772 mm, f/1.9

- lens: US10641994B2/embodiment-3
- source: US10641994B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.772
- f_number: 1.9
- half_field_deg: 42.96
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.772 mm at f/1.9, with a half field of
42.96 degrees.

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
- Half field: 42.96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.189 | air | stop in the patent, stop |
| 2 | 2.141 | 0.232 | 1.6997 / 38 | 1 in the patent, element 1, asphere |
| 3 | 3.066 | 0.098 | air | 2 in the patent, asphere |
| 4 | 5.436 | 0.857 | 2.0996 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 44.795 | 0.04 | air | 4 in the patent, asphere |
| 6 | 6.392 | 0.226 | 1.7293 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.865 | 0.193 | air | 6 in the patent, asphere |
| 8 | 10.842 | 0.348 | 1.5699 / 55.8 | 7 in the patent, element 4, asphere |
| 9 | -9.427 | 0.385 | air | 8 in the patent, asphere |
| 10 | -4.455 | 0.295 | 1.746 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -12.561 | 0.337 | air | 10 in the patent, asphere |
| 12 | 1.141 | 0.69 | 1.533 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.01893 | 0.494 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.49 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.31299 | -1.6786607E-02 | 9.308066E-03 | -1.8151555E-02 | 8.857093E-03 | -1.2869596E-02 | 3.260505E-03 | 1.34E-04 |
| 3 | 2.9869 | -2.6897984E-02 | -5.0468875E-02 | 4.3377377E-02 | 6.662644E-03 | -1.3920017E-02 | 2.217506E-03 | -2.880286E-03 |
| 4 | -0.7641 | 1.4826554E-02 | -3.5795775E-02 | 6.282858E-03 | 4.3337538E-02 | -2.3544868E-02 | -1.064065E-03 | -2.1248E-05 |
| 5 | 1246.9 | -1.4360986E-02 | 9.859669E-03 | -1.2846802E-01 | 7.4672054E-02 | 1.5006086E-02 | -1.4512337E-02 | 3.53144E-04 |
| 6 | 10.599 | -1.1910475E-01 | 4.392826E-03 | -3.6460108E-02 | -3.1639894E-02 | 8.6902322E-02 | -3.1235771E-02 | 6.96949E-05 |
| 7 | -13.287 | -1.1369791E-02 | 4.1835507E-02 | -1.2081716E-01 | 1.9642329E-01 | -1.3089129E-01 | 3.2067961E-02 | 7.03119E-04 |
| 8 | 39.792 | -2.6971492E-02 | -1.3443911E-02 | 7.0607345E-02 | -5.56176E-02 | 7.08666E-04 | 2.6777429E-02 | -1.2728117E-02 |
| 9 | 13.211 | -1.8211663E-02 | -6.2273533E-02 | 1.3135616E-01 | -9.6933648E-02 | 4.1613539E-02 | -7.243027E-03 | -5.91E-05 |
| 10 | -48.319 | 1.0610021E-01 | -2.9832916E-01 | 3.9580439E-01 | -4.3751873E-01 | 3.0510089E-01 | -1.16E-01 | 1.78E-02 |
| 11 | -83.905 | -1.0728536E-01 | 2.0484792E-01 | -2.6279674E-01 | 1.7459845E-01 | -6.5182465E-02 | 1.2646462E-02 | -1E-03 |
| 12 | -6.1688 | -1.0728536E-01 | 2.9222643E-02 | -3.489008E-03 | 3.29482E-05 | 4.66605E-05 | 2.81722E-06 | -1E-06 |
| 13 | -4.0194 | -1.3020282E-01 | 1.6538963E-02 | -2.709631E-03 | 1.87E-04 | 2.63E-06 | -7.52E-07 | 7.25E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.772 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.96 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
