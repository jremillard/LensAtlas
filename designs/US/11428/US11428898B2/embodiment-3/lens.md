# Miniature camera lens, 6 elements, 3.352 mm, f/2.15

- lens: US11428898B2/embodiment-3
- source: US11428898B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.352
- f_number: 2.15
- half_field_deg: 44.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.352 mm at f/2.15, with a half field
of 44.34 degrees.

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
- Half field: 44.335 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 2.235 | 0.386 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 81.002 | 0.126 | air | 2 in the patent, asphere |
| 4 | -51.505 | 0.62 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -74.021 | 0.063 | air | 4 in the patent, asphere |
| 6 | 10.693 | 0.21 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 7.028 | 0.272 | air | 6 in the patent, asphere |
| 8 | -3.709 | 0.399 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.906 | 0.153 | air | 8 in the patent, asphere |
| 10 | -0.777 | 0.288 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.125 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.117 | 0.945 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.124 | 1.029 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.0712 | -5.6579E-02 | -3.2467E-02 | 8.7871E-02 | -2.69E-01 | -2.6293E-01 | 1.3498E+00 | -1.1609E+00 |
| 3 | 115 | -4.2262E-02 | 2.5323E-02 | -1.8923E-01 | 1.3067E-01 | -1.18E-01 | 2.5322E-01 | -3.8346E-01 |
| 4 | -100.29 | 6.4842E-03 | -1.6962E-02 | 9.0944E-02 | -2.9024E-01 | -8.1291E-01 | 2.6433E+00 | -2.1163E+00 |
| 5 | -100.06 | -6.8876E-02 | -8.702E-02 | -2.2319E-02 | 1.6869E-01 | -3.102E-01 | 4.511E-02 | 1.0081E-01 |
| 6 | 74.87 | -1.6088E-01 | -1.3383E-01 | -5.9125E-02 | 1.7414E-01 | 7.0642E-02 | -1.7641E-01 | 8.6761E-02 |
| 7 | -0.68545 | -5.5565E-02 | -8.6373E-02 | -1.29E-02 | 4.8293E-02 | 2.542E-02 | -5.0642E-02 | 3.0259E-02 |
| 8 | -10.074 | -1.0521E-01 | 3.8586E-02 | -3.1209E-04 | -6.1202E-02 | -4.1579E-02 | 7.7504E-02 | -1.0656E-02 |
| 9 | 1.3465 | -1.0305E-01 | 5.9476E-02 | 1.7832E-02 | 1.202E-03 | 8.1158E-03 | 5.5423E-03 | -9.6508E-04 |
| 10 | -5.586 | -1.0851E-02 | -2.61E-03 | 1.08E-02 | -1.0691E-03 | -5.6255E-03 | -2.6066E-03 | 1.2944E-03 |
| 11 | -3.9853 | 4.7369E-02 | -1.5807E-02 | -1.943E-03 | 1.1409E-04 | 1.8625E-04 | 4.7241E-05 | 5.9942E-06 |
| 12 | -8.0618 | -6.7363E-02 | 1.0555E-02 | 1.2407E-04 | -4.9041E-05 | -8.8672E-06 | -2.8498E-06 | 5.209E-07 |
| 13 | -4.5376 | -3.6549E-02 | 6.9495E-03 | -9.4122E-04 | 5.5636E-05 | -4.3976E-07 | -5.8081E-08 | -5.3852E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.352 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.335 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
