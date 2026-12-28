# Miniature camera lens, 6 elements, 3.807 mm, f/2

- lens: US11314054B2/embodiment-3
- source: US11314054B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.807
- f_number: 2
- half_field_deg: 40.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.807 mm at f/2, with a half field of
40.34 degrees.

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
- Half field: 40.335 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.209 | 0.493 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | -11.814 | 0.103 | air | 2 in the patent, asphere |
| 4 | -9.883 | 0.396 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -8.995 | 0.035 | air | 4 in the patent, asphere |
| 6 | 3.266 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.994 | 0.382 | air | 6 in the patent, asphere |
| 8 | 37.402 | 0.293 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 8.37 | 0.29 | air | 8 in the patent, asphere |
| 10 | -11.189 | 0.708 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.132 | 0.437 | air | 10 in the patent, asphere |
| 12 | -5.962 | 0.402 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.5 | 0.781 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2255 | -4.1382E-02 | -1.1062E-01 | 7.4626E-02 | 1.1427E-01 | -5.9316E-01 | 6.872E-01 | -2.5757E-01 |
| 3 | 0 | -9.1529E-02 | 1.3472E-02 | -2.722E-02 | 3.0163E-02 | -1.6938E-02 | 0 | 0 |
| 4 | 0 | 5.9826E-02 | 5.3696E-02 | 9.6316E-03 | 1.3267E-02 | -1.5645E-03 | -2.7986E-02 | 1.4043E-02 |
| 5 | 0 | 6.0057E-02 | -5.1264E-02 | 2.49E-02 | 2.8876E-04 | 3.6802E-03 | 0 | 0 |
| 6 | 0 | -1.6453E-01 | 6.6962E-03 | 5.1929E-03 | 7.072E-03 | 7.9704E-03 | 2.2454E-02 | -1.6036E-02 |
| 7 | -8.7884 | -1.5318E-02 | -1.8875E-02 | 4.8486E-02 | -8.5427E-03 | -6.7282E-03 | 6.6775E-03 | 1.666E-03 |
| 8 | 0 | -1.5349E-01 | 7.0272E-02 | 5.1188E-03 | -2.126E-02 | -6.9447E-03 | 1.7134E-02 | -7.8502E-03 |
| 9 | 0 | -1.7249E-01 | 4.99E-02 | -7.7983E-04 | -4.8044E-03 | -2.4933E-03 | 1.5712E-03 | 3.6291E-04 |
| 10 | -9.1605 | -5.6558E-02 | -3.5644E-02 | 1.9081E-02 | -1.8166E-04 | -3.9686E-03 | -1.3692E-04 | 6.8853E-04 |
| 11 | -3.431 | -6.7449E-02 | 1.9979E-02 | -2.5583E-03 | -1.2207E-03 | 5.9278E-04 | 3.6955E-04 | -1.3932E-04 |
| 12 | 0 | -3.1718E-02 | 8.5085E-03 | -6.5209E-04 | 2.8367E-05 | -1.6453E-06 | -1.1738E-07 | 1.6465E-08 |
| 13 | -8.847 | -3.3183E-02 | 5.9165E-03 | -8.0486E-04 | 3.6867E-05 | 2.1527E-08 | -5.9306E-08 | 1.014E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.807 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.335 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
