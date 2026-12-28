# Miniature camera lens, 7 elements, 3.808 mm, f/2.3

- lens: US10451850B2/embodiment-3
- source: US10451850B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.808
- f_number: 2.3
- half_field_deg: 38.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.808 mm at f/2.3, with a half field of
38.53 degrees.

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
- Half field: 38.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04 | air | stop in the patent, stop |
| 2 | 5.729 | 0.2 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 4.581 | 0.19 | air | 2 in the patent, asphere |
| 4 | 2.771 | 0.403 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -6.972 | 0.03 | air | 4 in the patent, asphere |
| 6 | 3.296 | 0.212 | 1.7174 / 29.5 | 5 in the patent, element 3, asphere |
| 7 | 2.726 | 0.507 | air | 6 in the patent, asphere |
| 8 | 12.208 | 0.508 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | 3.831 | 0.108 | air | 8 in the patent, asphere |
| 10 | -12.139 | 1.314 | 1.5388 / 56.07 | 9 in the patent, element 5, asphere |
| 11 | -0.925 | 0.02 | air | 10 in the patent, asphere |
| 12 | 19.054 | 0.2 | 1.5388 / 56.07 | 11 in the patent, element 6, asphere |
| 13 | 5.908 | 0.462 | air | 12 in the patent, asphere |
| 14 | 5.227 | 0.2 | 1.8042 / 46.5 | 13 in the patent, element 7, asphere |
| 15 | 1.087 | 0.436 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.7932E-02 | 5.5927E-02 | -4.6144E-02 | 1.3983E-02 | -5.876E-02 | 7.7907E-02 | -2.5202E-02 |
| 3 | 22.253 | -8.6706E-02 | 6.0486E-02 | 1.2069E-02 | -2.2944E-01 | 9.8875E-02 | 1.8012E-01 | -1.9158E-01 |
| 4 | -11.482 | 1.5526E-02 | -1.9323E-02 | -5.5003E-03 | -1.0085E-01 | -9.9852E-02 | 2.0899E-01 | -1.5953E-01 |
| 5 | -18.773 | -6.5584E-02 | -5.1666E-02 | 9.2467E-02 | -1.9818E-01 | 1.6996E-02 | 1.3505E-01 | -9.3104E-02 |
| 6 | 0 | -4.7897E-02 | -5.4691E-02 | 8.7161E-02 | -5.9116E-02 | -8.4573E-03 | 7.2645E-02 | -3.5841E-02 |
| 7 | 0 | -6.6822E-02 | -5.3141E-02 | 6.0568E-02 | -2.3673E-02 | -3.6414E-02 | 4.407E-02 | -1.3509E-02 |
| 8 | -228.79 | -1.1986E-01 | -1.5251E-02 | -2.2997E-02 | 2.7573E-02 | 1.7564E-02 | -2.8479E-02 | 7.0639E-03 |
| 9 | 5.3868 | -1.0489E-01 | 2.7005E-03 | 3.0457E-03 | 6.7509E-04 | 1.8528E-03 | -1.0108E-03 | 1.3664E-04 |
| 10 | 33.351 | 7.1654E-04 | 2.2109E-02 | -8.5742E-03 | 2.0338E-04 | 1.1251E-03 | 7.4636E-05 | -1.7458E-04 |
| 11 | -3.2222 | -6.5352E-02 | 3.3678E-02 | -3.7243E-04 | -3.7441E-04 | -9.195E-05 | -2.8208E-05 | 5.9429E-06 |
| 12 | 88.547 | -1.8128E-02 | -2.0902E-03 | -4.5537E-04 | -2.5676E-04 | 2.1787E-05 | 9.9164E-06 | 9.6007E-07 |
| 13 | -28.49 | -1.799E-02 | -1.7066E-03 | -1.8042E-04 | 1.185E-05 | 4.2829E-06 | 1.0326E-06 | 2.131E-07 |
| 14 | -129.08 | -2.9987E-02 | 1.5256E-03 | 2.3279E-04 | 1.2326E-05 | -8.7553E-07 | -3.1544E-07 | -5.9025E-08 |
| 15 | -7.6845 | -3.0306E-02 | 3.6854E-03 | -3.0156E-04 | 3.8696E-06 | 1.0204E-06 | 1.9244E-07 | -3.2145E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.808 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -36.315 | mm | 0.291 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.684 | mm | 0.0295 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.82 | mm | 0.207 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.446 | mm | 0.0676 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.779 | mm | 0.0142 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.927 | mm | 0.127 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.737 | mm | 0.0139 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.53 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -36.6173), `f_element4` (calculated -8.52434): the
  high-dispersion element comes out about 1% stronger than printed, as if the patent computed it at
  another wavelength (about 555 nm) than the d-line index.
