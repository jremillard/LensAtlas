# Miniature camera lens, 3 elements, 2.309 mm, f/2.2

- lens: US11209619B2/embodiment-3
- source: US11209619B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.309
- f_number: 2.2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optrics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.309 mm at f/2.2, with a half field of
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
| 1 | infinity | -0.088 | air | stop in the patent, stop |
| 2 | 1.013 | 0.482 | 1.5446 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 92.873 | 0.262 | air | 2 in the patent, asphere |
| 4 | -0.666 | 0.231 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | -1.011 | 0.328 | air | 4 in the patent, asphere |
| 6 | 1.338 | 0.638 | 1.5352 / 56.12 | 5 in the patent, element 3, asphere |
| 7 | 1.629 | 0.574 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.176 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -11.16 | 1.1736E+00 | -9.1032E+00 | 9.1298E+01 | -5.9403E+02 | 2.0419E+03 | -3.3938E+03 | 1.934E+03 |
| 3 | -941.34 | -9.928E-01 | 1.0721E+01 | -1.6128E+02 | 1.1794E+03 | -4.69E+03 | 9.5919E+03 | -7.8596E+03 |
| 4 | -0.41413 | -5.2655E-01 | -7.6669E-01 | -1.9175E+01 | 8.0428E+02 | -6.1135E+03 | 2.0197E+04 | -2.5684E+04 |
| 5 | -1.1665 | -9.9525E-01 | 5.7388E+00 | -3.9064E+00 | -1.0704E+02 | 8.1652E+02 | -2.1372E+03 | 1.8929E+03 |
| 6 | -18.332 | -1.7052E-01 | -9.5777E-02 | 3.8448E-01 | -3.252E-01 | 1.0994E-01 | -9.2553E-03 | -1.4525E-03 |
| 7 | -0.86872 | -3.3753E-01 | 9.4467E-02 | 1.3692E-01 | -2.4207E-01 | 1.6429E-01 | -5.3198E-02 | 6.6624E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.309 | mm | 0.00924 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 1.851 | mm | 0.037 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
