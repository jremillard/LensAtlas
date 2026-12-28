# Miniature camera lens, 6 elements, 7.55 mm, f/1.88

- lens: US9063320B2/embodiment-1
- source: US9063320B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.55
- f_number: 1.88
- half_field_deg: 32.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographic lens and
photographic apparatus using the same". It has 6 elements and 12 aspheric surfaces. The focal length
is 7.55 mm at f/1.88, with a half field of 32.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.329 | 1.42 | 1.544 / 56.11 | element 1, asphere |
| 3 | -257.684 | 0.054 | air | asphere |
| 4 | infinity | 0.054 | air | stop |
| 5 | 7.15 | 0.6 | 1.651 / 21.54 | element 2, asphere |
| 6 | 3.183 | 0.632 | air | asphere |
| 7 | 6.753 | 0.55 | 1.544 / 56.11 | element 3, asphere |
| 8 | 5.146 | 0.144 | air | asphere |
| 9 | 6.375 | 0.746 | 1.544 / 56.11 | element 4, asphere |
| 10 | 15.638 | 0.592 | air | asphere |
| 11 | -16.478 | 1.6 | 1.531 / 55.75 | element 5, asphere |
| 12 | -1.599 | 0.127 | air | asphere |
| 13 | -8.632 | 0.9 | 1.544 / 56.11 | element 6, asphere |
| 14 | 1.909 | 0.54 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.528 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 7.8628E-04 | 2.879E-05 | 4.4982E-05 | 1.3676E-06 | 0 | 0 |
| 3 | 0 | -3.6876E-03 | 4.224E-03 | -1.0098E-03 | 7.2356E-05 | 0 | 0 |
| 5 | 0 | -2.1007E-02 | 8.1243E-03 | -1.8756E-03 | 1.3736E-04 | 0 | 0 |
| 6 | 0 | -2.1613E-02 | 5.4947E-03 | -1.09E-03 | 9.0234E-05 | 0 | 0 |
| 7 | 0 | -8.5226E-03 | -5.7846E-04 | 1.5515E-05 | 0 | 0 | 0 |
| 8 | 0 | -1.0873E-02 | -8.5762E-04 | 4.1969E-04 | -1.1431E-04 | 9.4499E-06 | 0 |
| 9 | 0 | -1.2824E-02 | 2.6316E-04 | 1.9175E-04 | -3.2604E-05 | 0 | 0 |
| 10 | 0 | -9.165E-03 | -3.1691E-05 | 0 | 0 | 0 | 0 |
| 11 | 0 | -5.5748E-03 | 2.8647E-04 | -5.9798E-04 | 1.2032E-04 | -1.316E-05 | 0 |
| 12 | -4.8627 | -1.2993E-02 | 2.1348E-03 | -3.527E-04 | 3.2928E-05 | -8.3881E-07 | 0 |
| 13 | -158.15 | -1.5226E-02 | 8.954E-04 | 3.4438E-05 | -3.3116E-06 | 5.9035E-08 | 0 |
| 14 | -8.1401 | -1.0316E-02 | 1.0846E-03 | -1.0864E-04 | 6.2976E-06 | -2.1372E-07 | 3.5743E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.55 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  distance to the image.
