# Miniature camera lens, 6 elements, 3.792 mm, f/2.2

- lens: US10247923B1/embodiment-1
- source: US10247923B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.792
- f_number: 2.2
- half_field_deg: 37.91
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.792 mm at f/2.2, with a half field of
37.91 degrees.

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
- Half field: 37.905 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.709 | 0.235 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 1.801 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.172 | 0.265 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | 1.864 | 0.255 | air | 4 in the patent, asphere |
| 6 | 2.358 | 0.266 | 2.0018 / 19.32 | 5 in the patent, element 3, asphere |
| 7 | 1.686 | 0.107 | air | 6 in the patent, asphere |
| 8 | 5.644 | 0.708 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -2.28 | 0.981 | air | 8 in the patent, asphere |
| 10 | -2.449 | 0.34 | 1.729 / 54.04 | 9 in the patent, element 5, asphere |
| 11 | -1.298 | 0.038 | air | 10 in the patent, asphere |
| 12 | 4.135 | 0.639 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.943 | 0.626 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.1679 | -1.5946E-02 | 8.4723E-02 | -7.0094E-02 | 8.8E-02 | 2.0032E-02 | -2.8539E-02 | 3.2077E-02 |
| 3 | -11.637 | -2.1226E-01 | 2.1225E-01 | 2.1531E-01 | -3.9241E-01 | 4.5247E-02 | 3.0216E-01 | -6.8913E-03 |
| 4 | 0.2302 | -3.7345E-01 | 1.7733E-01 | -2.5019E-01 | -1.5925E-01 | 1.4272E-01 | 2.2749E-01 | -1.8684E-01 |
| 5 | 1.0499 | 1.3891E-01 | -2.9268E-01 | 5.0325E-03 | 1.9963E-02 | 4.3931E-02 | -9.4167E-03 | -3.7343E-02 |
| 6 | 0.27569 | -2.1105E-01 | 8.3084E-02 | -3.7855E-04 | 5.3151E-03 | -2.6965E-02 | -2.2773E-02 | 1.7917E-02 |
| 7 | -0.15599 | -2.5732E-01 | 1.2764E-01 | -4.5276E-02 | -5.0207E-03 | -1.8935E-03 | 3.0939E-03 | 1.1412E-03 |
| 8 | -37.815 | 2.8775E-02 | -7.1905E-03 | -1.4064E-02 | 3.4236E-03 | 4.8215E-03 | 3.598E-04 | -7.7022E-04 |
| 9 | -0.33409 | -1.7325E-02 | 3.0365E-03 | -2.0616E-03 | 6.5222E-04 | 1.0861E-03 | 7.3589E-04 | 9.7573E-05 |
| 10 | -16.83 | 1.1818E-02 | -1.3966E-03 | -2.2002E-03 | 2.4962E-04 | 1.6176E-04 | -2.2029E-04 | 3.3389E-05 |
| 11 | -5.9028 | 1.9284E-02 | -6.5829E-03 | 5.1258E-03 | -4.404E-04 | -1.7336E-04 | -2.6743E-05 | 8.6946E-06 |
| 12 | -3.8042 | -1.2571E-01 | 2.0078E-02 | 7.5377E-04 | -3.8682E-05 | 1.8186E-06 | 4.3768E-06 | -5.053E-06 |
| 13 | -5.082 | -5.3501E-02 | 1.2608E-02 | -2.0493E-03 | 1.1597E-04 | 1.0247E-05 | -2.1967E-06 | 1.0448E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.792 | mm | 0.0152 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.905 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
