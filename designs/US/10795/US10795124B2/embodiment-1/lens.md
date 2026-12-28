# Miniature camera lens, 6 elements, 4.383 mm, f/2.2

- lens: US10795124B2/embodiment-1
- source: US10795124B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.383
- f_number: 2.2
- half_field_deg: 41.33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.383 mm at f/2.2, with a half field of
41.33 degrees.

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
- Half field: 41.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 1.974 | 0.49 | 1.5891 / 61.25 | 1 in the patent, element 1, asphere |
| 3 | 17.591 | 0.04 | air | 2 in the patent, asphere |
| 4 | 5.934 | 0.23 | 1.6613 / 20.37 | 3 in the patent, element 2, asphere |
| 5 | 3.167 | 0.34 | air | 4 in the patent, asphere |
| 6 | -4.919 | 0.23 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -8.83 | 0.247 | air | 6 in the patent, asphere |
| 8 | 16.429 | 0.448 | 1.713 / 53.87 | 7 in the patent, element 4, asphere |
| 9 | -29.782 | 0.711 | air | 8 in the patent, asphere |
| 10 | 3061.659 | 0.498 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.286 | 0.859 | air | 10 in the patent, asphere |
| 12 | -1.893 | 0.31 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.735 | 0.139 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.366E-03 | 1.3778E-02 | -2.0797E-02 | 9.241E-03 | 8.5272E-03 | -3.6547E-03 | 0 |
| 3 | 0 | 3.7383E-02 | -2.8539E-02 | 1.3583E-02 | 1.6197E-02 | 1.1218E-02 | -2.7059E-03 | -3.6136E-03 |
| 4 | 10.96 | -5.5109E-04 | -2.8709E-02 | 2.5258E-02 | 1.956E-02 | 1.0476E-03 | -3.6658E-03 | -2.6762E-03 |
| 5 | 0 | -5.0532E-02 | -2.4867E-03 | -5.5358E-03 | 2.8626E-03 | 8.8479E-03 | 5.4602E-03 | -5.0866E-03 |
| 6 | 14.634 | -3.9059E-02 | 5.6216E-02 | -7.3988E-03 | -6.5098E-04 | 7.8467E-04 | 5.2269E-04 | 2.1788E-03 |
| 7 | 29.169 | -3.4093E-02 | 8.9606E-02 | 1.3354E-02 | -1.3128E-02 | 8.8851E-04 | -5.7407E-03 | 3.4156E-03 |
| 8 | 0 | -9.0657E-02 | 3.6916E-02 | -1.1967E-03 | -4.8205E-04 | 5.8351E-04 | -3.852E-04 | 1.2254E-04 |
| 9 | 0 | -7.8889E-02 | 8.7949E-03 | -2.6882E-03 | 2.6471E-03 | -6.8172E-04 | -1.1823E-05 | 1.2998E-04 |
| 10 | -679.16 | -1.7014E-02 | 2.0292E-03 | -3.5132E-03 | 4.7198E-04 | -4.303E-06 | -6.3638E-06 | 1.7874E-06 |
| 11 | -0.38549 | 4.0299E-02 | 3.0306E-03 | -1.9838E-03 | 2.5144E-04 | -4.2168E-06 | -9.5163E-07 | -4.5805E-08 |
| 12 | -4.748 | -3.2822E-02 | 7.1629E-03 | 3.8143E-05 | -6.983E-05 | -5.3118E-06 | 1.4711E-06 | -6.6733E-08 |
| 13 | 3.255 | -2.9629E-02 | 3.1949E-03 | -2.3302E-04 | 5.1666E-06 | -4.8575E-06 | 8.2075E-07 | -3.7508E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.383 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.33 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
