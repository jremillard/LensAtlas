# Miniature camera lens, 6 elements, 3.359 mm, f/2.2

- lens: US10816769B2/embodiment-3
- source: US10816769B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.359
- f_number: 2.2
- half_field_deg: 41.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.359 mm at f/2.2, with a half field of
41.12 degrees.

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
- Half field: 41.125 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.044 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.352 | 0.077 | air | 2 in the patent, asphere |
| 4 | 2.202 | 0.264 | 1.903 / 31.005 | 3 in the patent, element 2, asphere |
| 5 | 4.495 | 0.071 | air | 4 in the patent, asphere |
| 6 | 2.683 | 0.448 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | -79.524 | 0.461 | air | 6 in the patent, asphere |
| 8 | -5.977 | 0.347 | 1.535 / 56.115 | 7 in the patent, element 4, asphere |
| 9 | -2.176 | 0.412 | air | 8 in the patent, asphere |
| 10 | -0.659 | 0.259 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -0.97 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.524 | 0.982 | 1.535 / 56.115 | 11 in the patent, element 6, asphere |
| 13 | 1.554 | 0.807 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.5593 | -1.5422E-01 | 1.6456E-01 | -2.1388E-01 | 1.5344E-01 | 8.9438E-02 | -8.6877E-02 | -4.596E-02 |
| 3 | -3.12 | -1.4905E-01 | 2.5479E-01 | -1.2493E-01 | -4.296E-01 | 1.8512E-01 | 8.1532E-01 | -7.2904E-01 |
| 4 | 4.003 | -1.2429E-01 | 2.0745E-01 | -2.3038E-01 | -1.2274E-01 | -8.5515E-02 | -1.7484E-01 | 3.6033E-01 |
| 5 | -127.55 | 1.1091E-01 | 1.6386E-02 | 1.0726E-01 | -2.1021E-01 | -3.6575E-01 | 1.0092E-01 | 4.5217E-01 |
| 6 | 3.9191 | -9.3713E-02 | 2.5944E-01 | -3.0636E-01 | -8.3213E-02 | 1.0298E-01 | 1.5959E-01 | -2.3615E-01 |
| 7 | 0 | -8.9131E-02 | -3.3821E-02 | -5.2816E-02 | 9.5213E-03 | -2.6324E-02 | 2.6634E-02 | -7.9988E-02 |
| 8 | 0.098221 | -1.3618E-01 | -6.4909E-02 | -2.6655E-02 | -3.1506E-02 | 4.2455E-02 | 3.3153E-02 | 3.0407E-03 |
| 9 | 2.603 | -5.9011E-02 | 7.2346E-03 | -1.413E-02 | -6.0665E-03 | 3.3532E-02 | 3.4299E-02 | -1.7675E-02 |
| 10 | -3.1723 | -7.5685E-02 | -7.681E-03 | -1.5752E-02 | 1.0811E-02 | 1.0818E-02 | -1.8537E-03 | -7.8252E-03 |
| 11 | -3.0514 | -1.9138E-02 | -1.3593E-02 | 6.9308E-03 | 2.5463E-03 | 1.0856E-03 | 7.4251E-04 | -1.7576E-04 |
| 12 | -11.869 | -1.1015E-01 | 1.6305E-02 | 6.5801E-04 | 7.4986E-05 | -1.6885E-05 | -2.332E-05 | 4.2153E-06 |
| 13 | -4.7658 | -5.4704E-02 | 1.2797E-02 | -2.1799E-03 | 1.6161E-04 | 2.702E-07 | -9.4251E-07 | 2.5526E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.359 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.125 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
