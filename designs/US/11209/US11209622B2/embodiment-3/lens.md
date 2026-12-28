# Miniature camera lens, 6 elements, 3.924 mm, f/2.1

- lens: US11209622B2/embodiment-3
- source: US11209622B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.924
- f_number: 2.1
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.924 mm at f/2.1, with a half field of
39.4 degrees.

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
- Half field: 39.395 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 2.137 | 0.22 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.559 | 0.03 | air | 2 in the patent, asphere |
| 4 | 3.38 | 0.649 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.431 | 0.125 | air | 4 in the patent, asphere |
| 6 | 133.597 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.979 | 0.401 | air | 6 in the patent, asphere |
| 8 | 3.189 | 0.506 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 3.732 | 0.38 | air | 8 in the patent, asphere |
| 10 | -36.737 | 0.622 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.295 | 0.39 | air | 10 in the patent, asphere |
| 12 | -3.69 | 0.392 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.687 | 0.741 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.3844 | -2.4095E-02 | -3.852E-02 | -3.768E-03 | -1.3636E-02 | -5.6652E-03 | 3.1338E-02 | -1.3484E-02 |
| 3 | -2.7074 | -2.8767E-02 | -1.4437E-02 | -1.3996E-02 | -2.7735E-03 | 9.7611E-03 | 6.4897E-03 | -5.7728E-03 |
| 4 | 2.119 | 4.023E-03 | 2.5264E-02 | -2.6044E-03 | -4.7352E-05 | -3.3684E-03 | -1.758E-03 | 1.1197E-03 |
| 5 | -3.3962 | 5.5372E-03 | -4.0032E-02 | 1.5691E-02 | 7.9312E-03 | -1.6087E-03 | -2.9712E-03 | 7.9092E-04 |
| 6 | 0 | -4.4628E-02 | -1.2486E-03 | 1.2341E-02 | 5.951E-03 | 6.1514E-04 | -8.8532E-04 | 1.1602E-04 |
| 7 | -13.917 | -3.7513E-03 | 1.3647E-02 | 8.4698E-03 | -2.7925E-03 | 2.2765E-04 | 1.6871E-03 | 7.7087E-04 |
| 8 | 0.16369 | -5.5362E-02 | 1.458E-02 | 1.6371E-04 | -1.2024E-03 | -3.0856E-04 | 5.0238E-06 | -2.1525E-05 |
| 9 | -0.018252 | -5.1923E-02 | 2.8348E-03 | 1.2029E-03 | -2.6422E-05 | -2.3177E-04 | -9.1907E-05 | 1.1025E-06 |
| 10 | 0 | -3.2688E-02 | -2.6317E-03 | -6.5292E-04 | -5.8092E-04 | -1.8029E-04 | -1.4624E-05 | 2.8886E-05 |
| 11 | -3.8908 | -2.9877E-02 | 1.326E-02 | 1.2755E-03 | -1.3262E-04 | -4.412E-05 | -9.1364E-06 | 4.9257E-07 |
| 12 | 0 | -1.5195E-02 | 2.9851E-03 | 2.7413E-04 | 1.9017E-05 | -1.1809E-06 | -5.925E-07 | -5.8214E-08 |
| 13 | -10.047 | -2.8199E-02 | 3.6309E-03 | -3.9023E-04 | -1.2271E-05 | 1.5301E-06 | 2.1021E-07 | -7.5296E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.924 | mm | 0.0157 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.395 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
