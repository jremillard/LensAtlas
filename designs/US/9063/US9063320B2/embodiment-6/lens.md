# Miniature camera lens, 6 elements, 7.5 mm, f/1.68

- lens: US9063320B2/embodiment-6
- source: US9063320B2
- example: Embodiment 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.5
- f_number: 1.68
- half_field_deg: 32.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographic lens and
photographic apparatus using the same". It has 6 elements and 10 aspheric surfaces. The focal length
is 7.5 mm at f/1.68, with a half field of 32.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.337 | 1.395 | 1.544 / 56.11 | element 1, asphere |
| 2 | -67.701 | 0.05 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | 7.379 | 0.58 | 1.651 / 21.54 | element 2, asphere |
| 5 | 3.29 | 0.64 | air | asphere |
| 6 | -38.072 | 0.55 | 1.544 / 56.11 | element 3 |
| 7 | -41.132 | 0.043 | air |  |
| 8 | 7.079 | 0.695 | 1.544 / 56.11 | element 4, asphere |
| 9 | 10.065 | 0.663 | air | asphere |
| 10 | -18.273 | 1.557 | 1.531 / 55.75 | element 5, asphere |
| 11 | -1.841 | 0.234 | air | asphere |
| 12 | -7.205 | 0.9 | 1.544 / 56.11 | element 6, asphere |
| 13 | 2.362 | 0.537 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.5 | 1.517 / 64.2 |  |
| 17 | infinity | 0.404 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.6654E-04 | -3.4471E-05 | 4.4125E-05 | 2.0032E-06 | 0 | 0 |
| 2 | 0 | -3.9715E-03 | 3.7979E-03 | -7.503E-04 | 4.8554E-05 | 0 | 0 |
| 4 | 0 | -2.407E-02 | 1.0138E-02 | -2.2174E-03 | 1.655E-04 | 0 | 0 |
| 5 | 0 | -2.5347E-02 | 8.8856E-03 | -1.9425E-03 | 1.6922E-04 | 0 | 0 |
| 8 | 0 | -1.2824E-02 | 2.6316E-04 | 1.9175E-04 | -3.2604E-05 | 0 | 0 |
| 9 | 0 | -1.1346E-02 | -1.0104E-04 | 5.338E-05 | -9.1268E-06 | 0 | 0 |
| 10 | 0 | -5.8678E-03 | -1.3478E-04 | -6.3827E-04 | 1.2626E-04 | -1.2268E-05 | 0 |
| 11 | -5.1027 | -1.3262E-02 | 1.9447E-03 | -3.8884E-04 | 3.205E-05 | -1.2964E-07 | 0 |
| 12 | -86.41 | -1.6075E-02 | 9.8423E-04 | 3.7361E-05 | -3.4192E-06 | 4.9999E-08 | 0 |
| 13 | -8.7169 | -1.0201E-02 | 1.0842E-03 | -1.0755E-04 | 6.2678E-06 | -2.1409E-07 | 3.6374E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  focal length, distance to the image.
