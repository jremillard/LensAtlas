# Wide-angle lens, 6 elements, 3.219 mm, f/2.05

- lens: US11402610B2/embodiment-1
- source: US11402610B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.219
- f_number: 2.05
- half_field_deg: 45.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.219 mm at f/2.05, with a half field of 45.2
degrees.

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
- Half field: 45.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop in the patent, stop |
| 2 | 4.778 | 0.285 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 10.346 | 0.029 | air | 2 in the patent, asphere |
| 4 | 2.27 | 0.555 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -10.464 | 0.158 | air | 4 in the patent, asphere |
| 6 | -12.769 | 0.212 | 1.6447 / 22.48 | 5 in the patent, element 3, asphere |
| 7 | 6.081 | 0.304 | air | 6 in the patent, asphere |
| 8 | -3.09 | 0.374 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.949 | 0.125 | air | 8 in the patent, asphere |
| 10 | -0.815 | 0.289 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.151 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.039 | 0.894 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.066 | 1.037 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 10.665 | -1.601E-01 | -1.3427E-01 | 1.9501E-02 | 6.9177E-01 | -1.5299E+00 | 1.117E+00 | -1.3705E-01 |
| 3 | -137.49 | -3.0642E-01 | 2.3535E-01 | -2.3145E-01 | 3.2342E-03 | 6.6157E-01 | -1.1398E+00 | 6.4568E-01 |
| 4 | -8.5653 | -4.684E-03 | 1.5513E-01 | -7.413E-02 | -8.8665E-02 | -1.0436E-02 | 4.8514E-02 | 2.8277E-02 |
| 5 | -49.052 | -5.7448E-03 | -1.0798E-01 | -1.8122E-01 | 1.8224E-01 | -1.1333E-02 | -1.7667E-02 | 5.944E-02 |
| 6 | 87.824 | -1.5083E-01 | -1.4811E-01 | -9.3699E-02 | 2.1765E-01 | 2.1383E-01 | -1.8089E-02 | -1.2954E-01 |
| 7 | 4.9206 | -5.0677E-02 | -7.5145E-02 | 2.2519E-02 | 8.4537E-02 | 1.7812E-02 | -4.7755E-02 | 2.5568E-02 |
| 8 | -4.1722 | -1.1315E-01 | 3.361E-02 | 5.6229E-03 | -4.897E-02 | -2.488E-02 | 8.0024E-02 | -5.0058E-04 |
| 9 | 1.5214 | -1.0843E-01 | 5.7746E-02 | 2.5575E-02 | 8.8461E-03 | 1.2515E-02 | 5.8725E-03 | -2.8737E-03 |
| 10 | -6.2639 | -3.8908E-03 | 3.0165E-03 | 9.8609E-03 | -1.7808E-03 | -6.1088E-03 | -2.1908E-03 | 1.3249E-03 |
| 11 | -3.5101 | 4.6545E-02 | -1.6086E-02 | -1.7982E-03 | 1.7025E-04 | 1.3866E-04 | 1.8139E-05 | 3.6402E-06 |
| 12 | -7.2286 | -7.151E-02 | 1.1103E-02 | 1.4038E-04 | -4.6431E-05 | -7.2001E-06 | -2.2266E-06 | 3.7549E-07 |
| 13 | -4.355 | -3.8805E-02 | 7.0839E-03 | -9.2913E-04 | 5.4988E-05 | -5.9794E-07 | -1.3069E-07 | 7.0178E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.219 | mm | 0.0129 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.205 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
