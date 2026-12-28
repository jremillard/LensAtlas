# Miniature camera lens, 6 elements, 3.763 mm, f/2.2

- lens: US10558016B2/embodiment-2
- source: US10558016B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.763
- f_number: 2.2
- half_field_deg: 38.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.763 mm at f/2.2, with a half field of
38.26 degrees.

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
- Half field: 38.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.446 | 0.235 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.5 | 0.067 | air | 2 in the patent, asphere |
| 4 | 1.057 | 0.3 | 1.5935 / 67 | 3 in the patent, element 2, asphere |
| 5 | 1.784 | 0.263 | air | 4 in the patent, asphere |
| 6 | 2.627 | 0.238 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.754 | 0.202 | air | 6 in the patent, asphere |
| 8 | 5.486 | 0.792 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.243 | 0.702 | air | 8 in the patent, asphere |
| 10 | -3.31 | 0.4 | 1.9229 / 20.88 | 9 in the patent, element 5, asphere |
| 11 | -5.653 | 0.172 | air | 10 in the patent, asphere |
| 12 | 1.18 | 0.587 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.96 | 0.533 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.49453 | -3.7471E-02 | 1.1328E-01 | -6.3852E-02 | 5.9943E-02 | -4.8052E-02 | 1.6684E-01 | -9.3699E-02 |
| 3 | -8.4725 | -2.4609E-01 | 2.7962E-01 | 2.434E-01 | -5.3931E-01 | 3.6832E-02 | 7.4482E-01 | -3.4754E-01 |
| 4 | 0.01008 | -4.5393E-01 | 2.035E-01 | -1.7812E-01 | -1.3347E-01 | 1.051E-01 | 1.7503E-01 | -1.9225E-01 |
| 5 | 0.70189 | 1.6462E-02 | -2.7663E-01 | 1.275E-01 | 1.4378E-02 | -3.3703E-02 | -7.9393E-02 | 3.212E-02 |
| 6 | -0.30106 | -2.4139E-01 | 1.3992E-01 | 1.445E-02 | -1.1451E-02 | -1.9453E-02 | -8.337E-03 | 3.3905E-03 |
| 7 | -0.35581 | -2.7246E-01 | 1.8626E-01 | -4.8491E-02 | -3.9056E-03 | -5.3917E-03 | 3.8405E-03 | 4.5249E-03 |
| 8 | -16.431 | -1.3818E-02 | -1.4985E-03 | 2.5899E-02 | -1.2678E-02 | -5.6624E-03 | 1.0134E-03 | 1.0401E-03 |
| 9 | -0.60447 | -1.518E-02 | -1.542E-03 | 1.0622E-02 | 1.8252E-03 | -7.248E-04 | -3.5754E-04 | -3.3752E-04 |
| 10 | -70.563 | -2.7243E-02 | 4.6854E-03 | 2.934E-04 | 8.5231E-04 | 1.2733E-04 | -1.4779E-04 | 1.7132E-05 |
| 11 | 3.1877 | 1.8939E-02 | -1.0546E-02 | 3.9861E-03 | -3.0263E-04 | 4.5535E-05 | 5.1502E-05 | -1.5076E-05 |
| 12 | -6.4948 | -9.68E-02 | 1.559E-02 | -2.725E-03 | 2.3415E-04 | 7.6987E-05 | 1.1901E-05 | -3.998E-06 |
| 13 | -3.7797 | -5.6354E-02 | 1.1731E-02 | -1.7189E-03 | 8.1871E-05 | 1.3477E-05 | -2.3473E-06 | 1.0093E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.763 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.26 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
