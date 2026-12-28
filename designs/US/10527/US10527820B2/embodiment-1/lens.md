# Miniature camera lens, 6 elements, 3.844 mm, f/2.1

- lens: US10527820B2/embodiment-1
- source: US10527820B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.844
- f_number: 2.1
- half_field_deg: 37.84
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.844 mm at f/2.1, with a half field of
37.84 degrees.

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
- Half field: 37.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 1.989 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.5106 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.646 | 0.579 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -16.1912 | 0.564 | air | 4 in the patent, asphere |
| 6 | -6.4254 | 0.33 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -65257.3423 | 0.417 | air | 6 in the patent, asphere |
| 8 | -2.6443 | 0.397 | 1.72 / 46.02 | 7 in the patent, element 4, asphere |
| 9 | -2.0439 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.2028 | 0.645 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -8.4413 | 0.617 | air | 10 in the patent, asphere |
| 12 | -2.2747 | 0.228 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | 5.4923 | 0.129 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.1609 | -4.6166E-02 | 2.3996E-03 | -1.8613E-02 | -1.2347E-01 | 2.5223E-01 | -2.0328E-01 | 6.3845E-02 |
| 3 | -5.4153 | -1.1409E-02 | 2.4382E-02 | -2.4476E-01 | 3.7978E-01 | -3.4947E-01 | 1.8602E-01 | -3.992E-02 |
| 4 | -7.1043 | 7.9037E-02 | 1.1318E-02 | -1.1435E-01 | 1.7577E-01 | -7.4785E-02 | -1.8737E-02 | 1.4917E-02 |
| 5 | 115.96 | -3.9064E-02 | 7.4249E-03 | 8.0085E-02 | -2.0151E-01 | 3.2313E-01 | -2.479E-01 | 6.606E-02 |
| 6 | 7.5486 | -1.8847E-01 | -7.4907E-03 | 8.2696E-02 | -2.8946E-02 | -1.1862E-02 | 4.6254E-02 | -3.5691E-02 |
| 7 | 106.23 | -1.4236E-01 | 1.7053E-02 | 2.1417E-02 | 6.3489E-03 | 3.3558E-03 | -4.0117E-03 | 4.5478E-04 |
| 8 | 2.4137 | 9.9328E-02 | -6.202E-02 | 1.1884E-02 | 7.2783E-03 | -1.8816E-03 | -3.1843E-03 | 1.9174E-03 |
| 9 | -5.3789 | -4.759E-02 | 2.0991E-02 | -5.703E-03 | -1.9604E-03 | -5.1652E-04 | 1.0744E-04 | 2.2734E-04 |
| 10 | -3.4642 | -6.6833E-02 | 1.7045E-02 | -5.3459E-03 | -8.7527E-04 | 2.2433E-04 | 1.0108E-04 | -1.264E-05 |
| 11 | 16.538 | -2.6684E-03 | -1.1204E-02 | 4.1495E-04 | 2.2952E-04 | 2.2475E-05 | 5.2734E-06 | 1.5429E-06 |
| 12 | -2.7464 | -4.8505E-02 | 7.5331E-03 | 1.0398E-03 | -1.143E-04 | -3.933E-05 | -5.6388E-06 | 1.4149E-06 |
| 13 | -0.020815 | -6.271E-02 | 1.5232E-02 | -1.9097E-03 | 1.4465E-05 | 9.9007E-06 | 6.7585E-07 | -1.4383E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.844 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.84 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
