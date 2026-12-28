# Miniature camera lens, 6 elements, 4.01 mm, f/2.2

- lens: US10712535B2/embodiment-3
- source: US10712535B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2.2
- half_field_deg: 44.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.01 mm at f/2.2, with a half field of
44.38 degrees.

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
- Half field: 44.385 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 2.088 | 0.361 | 1.618 / 63.33 | 1 in the patent, element 1, asphere |
| 3 | 5.212 | 0.045 | air | 2 in the patent, asphere |
| 4 | 3.459 | 0.205 | 1.8929 / 20.36 | 3 in the patent, element 2, asphere |
| 5 | 3.161 | 0.355 | air | 4 in the patent, asphere |
| 6 | -4.402 | 0.21 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | -14.777 | 0.083 | air | 6 in the patent, asphere |
| 8 | 5.959 | 0.497 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -14.69 | 0.78 | air | 8 in the patent, asphere |
| 10 | 18.309 | 0.721 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.85 | 0.726 | air | 10 in the patent, asphere |
| 12 | -1.719 | 0.25 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.559 | 0.196 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.25746 | 2.8368E-03 | 4.4092E-03 | -1.4921E-02 | 1.4202E-02 | 1.9446E-03 | -7.9172E-03 | 4.5837E-03 |
| 3 | -55.472 | -8.1684E-03 | -7.7229E-03 | 2.2095E-02 | 1.0738E-02 | -2.1563E-03 | -1.1175E-02 | 7.6191E-03 |
| 4 | -12.048 | -3.7588E-02 | -9.6335E-03 | 2.8378E-02 | 1.7125E-02 | -4.3987E-03 | -8.4011E-03 | 1.2376E-03 |
| 5 | 0.50287 | -4.4268E-02 | -3.0044E-02 | 1.355E-02 | 1.3393E-02 | -1.6659E-03 | -8.2269E-03 | 5.1257E-03 |
| 6 | 13.509 | 6.8055E-03 | -2.8653E-03 | -7.577E-03 | -1.0168E-03 | -2.3392E-03 | 1.1139E-03 | 1.2604E-02 |
| 7 | 95 | -3.506E-02 | 5.5701E-02 | 1.4766E-02 | -1.3465E-02 | -3.0128E-04 | -4.1911E-04 | 1.5534E-03 |
| 8 | -39.533 | -9.323E-02 | 4.6875E-02 | -7.2656E-04 | -1.4727E-03 | -2.6498E-04 | -2.7253E-04 | 1.0946E-04 |
| 9 | 0 | -5.9434E-02 | -2.0022E-03 | -5.9576E-03 | 4.212E-03 | 2.8739E-05 | -1.8195E-04 | 1.5845E-04 |
| 10 | 63.286 | -3.6263E-02 | 1.0967E-02 | -3.3205E-03 | -3.9314E-05 | 6.8798E-05 | 6.1186E-07 | 2.6548E-08 |
| 11 | -0.61121 | 2.0382E-02 | 6.1837E-03 | -6.3567E-04 | -4.0949E-06 | -1.0869E-06 | -4.1237E-08 | -7.1181E-09 |
| 12 | -2.6907 | -2.4669E-02 | 5.163E-03 | 1.4275E-04 | -6.0002E-05 | 1.4992E-06 | -1.567E-09 | 3.0212E-10 |
| 13 | 0.7462 | -3.3817E-02 | 3.1593E-03 | -1.7741E-04 | 8.3951E-06 | -5.8993E-06 | 8.2576E-07 | -3.3531E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.385 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
