# Miniature camera lens, 6 elements, 4.409 mm, f/2.2

- lens: US10409035B2/embodiment-2
- source: US10409035B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.409
- f_number: 2.2
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.409 mm at f/2.2, with a half field of
41.4 degrees.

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
- Half field: 41.395 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.95 | 0.466 | 1.7335 / 51.78 | 1 in the patent, element 1, asphere |
| 3 | 6.691 | 0.044 | air | 2 in the patent, asphere |
| 4 | 6.894 | 0.261 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.165 | 0.394 | air | 4 in the patent, asphere |
| 6 | -17.927 | 0.703 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -4.892 | 0.279 | air | 6 in the patent, asphere |
| 8 | -4.087 | 0.336 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -11.692 | 0.358 | air | 8 in the patent, asphere |
| 10 | 3.317 | 0.555 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -10.067 | 0.826 | air | 10 in the patent, asphere |
| 12 | -1.433 | 0.281 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.468 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.41804 | 3.5055E-03 | -4.6455E-03 | -1.7772E-02 | 1.096E-03 | -9.7631E-03 | 4.4581E-03 | -7.4405E-03 |
| 3 | 15.527 | -1.2763E-01 | 9.0512E-02 | -3.587E-02 | -3.4786E-02 | 7.513E-03 | 4.9963E-03 | -3.4762E-03 |
| 4 | 31.245 | -1.5507E-01 | 1.9027E-01 | -5.5271E-02 | -2.6637E-02 | 5.6099E-03 | 9.6199E-03 | -4.3435E-03 |
| 5 | 5.5017 | -3.272E-02 | 7.0787E-02 | -2.7417E-02 | 2.0866E-02 | -3.1751E-02 | 4.2477E-02 | -2.2392E-02 |
| 6 | 0 | -6.641E-02 | -1.4168E-02 | -1.4785E-02 | -1.2338E-02 | 3.3904E-02 | -1.9102E-02 | 1.8404E-02 |
| 7 | -25.718 | -7.1173E-02 | -1.8153E-02 | 9.7723E-03 | 6.3438E-03 | -1.2885E-02 | 9.4587E-03 | -1.1247E-03 |
| 8 | -35.937 | -1.2896E-01 | 7.1614E-02 | -1.3646E-02 | -2.3199E-04 | 2.5001E-03 | -1.2934E-03 | 1.0188E-04 |
| 9 | -34.096 | -1.2043E-01 | 5.9733E-02 | -1.2778E-03 | -2.1427E-03 | -3.228E-04 | 1.1442E-04 | -1.0245E-06 |
| 10 | -3.1568 | -6.4667E-02 | 2.6055E-03 | 2.0032E-04 | -9.6768E-04 | 5.8193E-04 | -1.9373E-04 | 2.0428E-05 |
| 11 | 0 | 3.0285E-02 | -3.0283E-02 | 9.0845E-03 | -1.5811E-03 | 1.6808E-04 | -1.699E-05 | 1.0279E-06 |
| 12 | -1.7111 | 2.2052E-02 | -1.5704E-02 | 5.8172E-03 | -9.9031E-04 | 8.9642E-05 | -4.2317E-06 | 8.3872E-08 |
| 13 | -16.176 | 4.5377E-03 | -8.3323E-03 | 2.6498E-03 | -5.1181E-04 | 5.2723E-05 | -2.6552E-06 | 5.9651E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.409 | mm | 0.0176 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.395 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
