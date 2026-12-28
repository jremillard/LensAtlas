# Miniature camera lens, 6 elements, 3.801 mm, f/2.1

- lens: US10520706B2/embodiment-2
- source: US10520706B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.801
- f_number: 2.1
- half_field_deg: 38.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.801 mm at f/2.1, with a half field of
38.09 degrees.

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
- Half field: 38.085 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 2.1431 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.7526 | 0.151 | air | 2 in the patent, asphere |
| 4 | 1.8637 | 0.597 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -13.4349 | 0.42 | air | 4 in the patent, asphere |
| 6 | -122.4588 | 0.295 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 7.9077 | 0.337 | air | 6 in the patent, asphere |
| 8 | -2.7637 | 0.908 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.291 | 0.03 | air | 8 in the patent, asphere |
| 10 | 5.8643 | 0.218 | 1.804 / 46.57 | 9 in the patent, element 5, asphere |
| 11 | 17.3884 | 0.437 | air | 10 in the patent, asphere |
| 12 | -6.9127 | 0.478 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.573 | 0.397 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2145 | -6.0911E-02 | 2.0299E-02 | -4.5845E-02 | -1.0078E-01 | 2.626E-01 | -2.085E-01 | 5.6478E-02 |
| 3 | -5.4446 | -2.4316E-02 | 2.6957E-02 | -2.5222E-01 | 3.9402E-01 | -3.3959E-01 | 1.8891E-01 | -5.1632E-02 |
| 4 | -4.3153 | 4.3702E-02 | 1.7159E-02 | -8.5364E-02 | 1.1682E-01 | -9.0889E-02 | 3.768E-02 | -1.5499E-03 |
| 5 | 67.867 | -5.9204E-02 | 8.8941E-03 | 6.3498E-02 | -2.1521E-01 | 3.2222E-01 | -2.4564E-01 | 7.9317E-02 |
| 6 | -99.451 | -2.2825E-01 | 1.7489E-03 | 2.9735E-02 | 1.5096E-02 | 2.638E-02 | -2.1225E-02 | -1.0883E-03 |
| 7 | -45.56 | -1.4019E-01 | -6.7294E-04 | 1.6355E-02 | 9.4149E-03 | 4.1603E-03 | -3.9574E-03 | 4.3202E-05 |
| 8 | 3.397 | 5.667E-02 | -8.4461E-02 | 1.8267E-02 | 1.4552E-04 | -1.1692E-02 | 4.3925E-03 | 3.63E-03 |
| 9 | -2.5562 | -8.5678E-02 | 2.6492E-02 | -7.2059E-03 | -1.4349E-03 | -3.9376E-04 | -9.3773E-05 | 3.8419E-04 |
| 10 | 4.3542 | -4.5645E-02 | 9.0366E-03 | -3.0071E-03 | -7.3864E-04 | 5.1833E-05 | 8.5565E-05 | -7.975E-06 |
| 11 | 71.221 | 1.7517E-02 | -9.1338E-03 | -5.6901E-04 | 1.2027E-04 | -5.2472E-06 | -5.3685E-07 | 1.7741E-06 |
| 12 | -1.7874 | -3.5356E-03 | 2.6079E-03 | 2.7996E-04 | -1.8467E-04 | -3.5233E-05 | -5.1888E-07 | 1.7709E-06 |
| 13 | -5.8263 | -3.8442E-02 | 9.5716E-03 | -1.6148E-03 | 8.1301E-05 | 5.2383E-06 | -5.6154E-08 | -6.6513E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.801 | mm | 0.0152 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.085 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
