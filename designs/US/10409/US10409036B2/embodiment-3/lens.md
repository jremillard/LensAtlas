# Miniature camera lens, 6 elements, 4.219 mm, f/2.2

- lens: US10409036B2/embodiment-3
- source: US10409036B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.219
- f_number: 2.2
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.219 mm at f/2.2, with a half field of
42.3 degrees.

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
- Half field: 42.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.704 | 0.6 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 4.031 | 0.12 | air | 2 in the patent, asphere |
| 4 | 4.725 | 0.161 | 2.1019 / 16.79 | 3 in the patent, element 2, asphere |
| 5 | 3.456 | 0.374 | air | 4 in the patent, asphere |
| 6 | -52.998 | 0.715 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -3.751 | 0.175 | air | 6 in the patent, asphere |
| 8 | -3.738 | 0.257 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -7.529 | 0.335 | air | 8 in the patent, asphere |
| 10 | 2.264 | 0.597 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 108.338 | 0.965 | air | 10 in the patent, asphere |
| 12 | -1.453 | 0.194 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | -11.968 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.135 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.042942 | 1.813E-02 | -1.6708E-02 | 1.8636E-02 | 3.7672E-02 | -2.1721E-02 | -2.5502E-02 | 2.2839E-02 |
| 3 | 14.521 | -8.1945E-02 | 6.2701E-02 | -7.3991E-04 | 4.6633E-03 | 2.9735E-03 | -1.9709E-02 | 1.5387E-03 |
| 4 | 18.667 | -1.1435E-01 | 1.2966E-01 | -4.9298E-02 | -3.0479E-03 | -4.1928E-04 | -8.4329E-03 | -1.0818E-02 |
| 5 | 5.8581 | -6.6401E-02 | 1.1722E-01 | -2.9264E-02 | -9.2094E-04 | -4.0733E-02 | 4.147E-02 | -1.5874E-02 |
| 6 | 0 | -6.468E-02 | 1.324E-02 | -2.3861E-02 | -2.0912E-02 | 2.2556E-02 | -2.4935E-02 | 1.7816E-02 |
| 7 | 1.0711 | -6.617E-02 | -8.8442E-03 | -3.9047E-03 | 1.0895E-03 | -1.2349E-02 | 1.0665E-02 | -3.2973E-03 |
| 8 | -30.693 | -1.2141E-01 | 7.353E-02 | -1.3347E-02 | -3.2922E-04 | 2.3984E-03 | -1.2581E-03 | 1.8574E-04 |
| 9 | 1.0325 | -1.255E-01 | 6.0262E-02 | -7.6716E-04 | -1.94E-03 | -2.8593E-04 | 1.0439E-04 | -3.7847E-06 |
| 10 | -4.4381 | -4.7699E-02 | 5.4382E-03 | -2.751E-03 | -8.2031E-04 | 6.8757E-04 | -1.8221E-04 | 1.4671E-05 |
| 11 | 980.41 | 4.1269E-02 | -3.2175E-02 | 8.9371E-03 | -1.5543E-03 | 1.7945E-04 | -1.564E-05 | 8.4203E-07 |
| 12 | -1.4612 | 1.957E-02 | -1.5757E-02 | 5.8461E-03 | -9.8363E-04 | 9.0744E-05 | -4.156E-06 | 4.8157E-08 |
| 13 | 5.5276 | 6.8322E-03 | -8.0286E-03 | 2.6821E-03 | -5.0925E-04 | 5.2774E-05 | -2.6832E-06 | 5.3831E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.219 | mm | 0.0169 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.3 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
