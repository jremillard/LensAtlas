# Miniature camera lens, 7 elements, 5.54 mm, f/1.6

- lens: US11221466B2/embodiment-1
- source: US11221466B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.54
- f_number: 1.6
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 5.54 mm at f/1.6, with a half field of
39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.695 | air | stop in the patent, stop |
| 2 | 2.391 | 0.967 | 1.545 / 55.81 | 1 in the patent, element 1, asphere |
| 3 | 8.521 | 0.091 | air | 2 in the patent, asphere |
| 4 | 4.678 | 0.255 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 3.315 | 0.747 | air | 4 in the patent, asphere |
| 6 | 13.812 | 0.236 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 7.163 | 0.056 | air | 6 in the patent, asphere |
| 8 | 11.792 | 0.613 | 1.545 / 55.81 | 7 in the patent, element 4, asphere |
| 9 | -26.707 | 0.449 | air | 8 in the patent, asphere |
| 10 | 4.015 | 0.32 | 1.6359 / 23.82 | 9 in the patent, element 5, asphere |
| 11 | 2.97 | 0.263 | air | 10 in the patent, asphere |
| 12 | 2.615 | 0.516 | 1.545 / 55.81 | 11 in the patent, element 6, asphere |
| 13 | -19.942 | 0.651 | air | 12 in the patent, asphere |
| 14 | -4.591 | 0.466 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | 3.479 | 0.281 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.558 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.06219 | -1.833E-04 | 3.4177E-03 | -6.1285E-03 | 7.2891E-03 | -5.5252E-03 | 2.6066E-03 | -7.4889E-04 |
| 3 | -16.439 | -4.9708E-02 | 5.0118E-02 | -3.3692E-02 | 1.4738E-02 | -3.6822E-03 | 1.1844E-04 | 2.1223E-04 |
| 4 | 4.1808 | -8.5737E-02 | 6.2553E-02 | -2.1309E-02 | -1.0866E-02 | 1.9309E-02 | -1.2071E-02 | 4.1504E-03 |
| 5 | 3.5757 | -4.7288E-02 | 2.0459E-02 | 1.984E-02 | -5.7826E-02 | 6.7876E-02 | -4.8107E-02 | 2.1079E-02 |
| 6 | 66.952 | -3.2461E-02 | -3.5052E-03 | -1.0305E-04 | 1.4161E-02 | -3.6275E-02 | 3.5652E-02 | -1.784E-02 |
| 7 | -32.198 | -2.1647E-02 | -2.8725E-02 | 5.3913E-02 | -4.6167E-02 | 1.8563E-02 | -4.1608E-03 | 1.0298E-03 |
| 8 | 20.153 | -3.0275E-02 | -1.3858E-02 | 2.8748E-03 | 4.1728E-02 | -6.0606E-02 | 3.8204E-02 | -1.2484E-02 |
| 9 | 60.376 | -4.0433E-02 | 2.6811E-02 | -5.6267E-02 | 6.3608E-02 | -4.5274E-02 | 2.0825E-02 | -5.9445E-03 |
| 10 | -26.407 | -4.8109E-02 | 7.0223E-02 | -5.8531E-02 | 2.8054E-02 | -8.6888E-03 | 1.6025E-03 | -1.3362E-04 |
| 11 | -19.596 | -8.9626E-02 | 7.5038E-02 | -3.9268E-02 | 1.0989E-02 | -1.4111E-03 | -1.1062E-04 | 7.3997E-05 |
| 12 | -9.1461 | -1.1892E-02 | -2.1018E-02 | 1.48E-02 | -6.3386E-03 | 1.4323E-03 | -1.5457E-04 | 4.3484E-07 |
| 13 | 40.061 | 4.4565E-02 | -4.9467E-02 | 2.3928E-02 | -7.1938E-03 | 1.3882E-03 | -1.7393E-04 | 1.3925E-05 |
| 14 | -0.59168 | -8.7411E-02 | 2.3647E-02 | -1.761E-03 | -1.1223E-04 | 2.7484E-05 | -1.6301E-06 | 1.3984E-08 |
| 15 | -15.882 | -5.7998E-02 | 2.0122E-02 | -4.6306E-03 | 7.3459E-04 | -8.6272E-05 | 7.3108E-06 | -4.0626E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.1897E-04 | -8.276E-06 |
| 3 | -5.7545E-05 | 4.9179E-06 |
| 4 | -7.6934E-04 | 6.0472E-05 |
| 5 | -5.2606E-03 | 5.7537E-04 |
| 6 | 4.5178E-03 | -4.5075E-04 |
| 7 | -2.9897E-04 | 3.8729E-05 |
| 8 | 2.0811E-03 | -1.4078E-04 |
| 9 | 9.5274E-04 | -6.4873E-05 |
| 10 | -2.8405E-06 | 9.0957E-07 |
| 11 | -1.096E-05 | 5.702E-07 |
| 12 | 1.5972E-06 | -1.0905E-07 |
| 13 | -6.5441E-07 | 1.3772E-08 |
| 14 | 2.0417E-09 | -5.8484E-11 |
| 15 | 1.2918E-08 | -1.7642E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.54 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.6 deg | 4.636 | mm | 0.0927 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
