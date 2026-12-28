# Miniature camera lens, 3 elements, 2.294 mm, f/2.2

- lens: US11209619B2/embodiment-1
- source: US11209619B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.294
- f_number: 2.2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optrics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.294 mm at f/2.2, with a half field of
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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop in the patent, stop |
| 2 | 1.15 | 0.462 | 1.5446 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 60.597 | 0.262 | air | 2 in the patent, asphere |
| 4 | -0.872 | 0.275 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | -1.317 | 0.378 | air | 4 in the patent, asphere |
| 6 | 1.084 | 0.61 | 1.5352 / 56.12 | 5 in the patent, element 3, asphere |
| 7 | 1.292 | 0.674 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.126 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -16.761 | 1.6045E+00 | -1.3804E+01 | 1.1118E+02 | -6.1263E+02 | 1.9807E+03 | -3.4017E+03 | 2.3101E+03 |
| 3 | 113.6 | -8.8585E-01 | 9.5547E+00 | -1.4087E+02 | 1.1337E+03 | -5.3207E+03 | 1.3348E+04 | -1.3743E+04 |
| 4 | 0.23177 | -1.551E+00 | 1.9036E+01 | -2.2981E+02 | 1.7763E+03 | -7.5054E+03 | 1.6743E+04 | -1.5548E+04 |
| 5 | -9.9335 | -1.2056E+00 | -2.4897E-01 | 3.2685E+01 | -1.7375E+02 | 4.9791E+02 | -6.9349E+02 | 3.502E+02 |
| 6 | -8.858 | -2.0187E-01 | -1.3561E-01 | 4.3574E-01 | -3.4386E-01 | 1.0088E-01 | -1.8201E-03 | -2.4415E-03 |
| 7 | -0.86872 | -3.9344E-01 | 9.0666E-02 | 1.797E-01 | -2.6684E-01 | 1.6407E-01 | -4.9303E-02 | 5.8234E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.294 | mm | 0.00918 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 1.851 | mm | 0.037 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
