# Wide-angle lens, 6 elements, 3.166 mm, f/2.2

- lens: US11204486B2/embodiment-2
- source: US11204486B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.166
- f_number: 2.2
- half_field_deg: 45.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.166 mm at f/2.2, with a half field of 45.3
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
- Half field: 45.295 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 4.894 | 0.22 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 9.565 | 0.035 | air | 2 in the patent, asphere |
| 4 | 3.692 | 0.656 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -5.391 | 0.265 | air | 4 in the patent, asphere |
| 6 | 5.152 | 0.214 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 5.698 | 0.306 | air | 6 in the patent, asphere |
| 8 | -0.832 | 0.22 | 1.6713 / 19.24 | 7 in the patent, element 4, asphere |
| 9 | -1.355 | 0.03 | air | 8 in the patent, asphere |
| 10 | 4.585 | 0.728 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -3.288 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.554 | 0.708 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.071 | 0.954 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 4.9805 | -5.7995E-02 | 1.7234E-01 | -2.5694E-01 | -1.491E-02 | 1.6659E-01 | 5.6172E-01 | -6.4963E-01 |
| 3 | 61.711 | 4.3575E-02 | 1.7249E-01 | -3.373E-01 | -2.0702E-01 | 3.5499E-01 | 1.4809E+00 | -3.5214E-01 |
| 4 | -12.996 | 4.8218E-02 | 5.246E-02 | -3.6257E-01 | -2.7926E-01 | 3.158E-01 | 2.1268E+00 | -1.2729E+00 |
| 5 | 0 | -2.0216E-01 | -9.9818E-02 | 1.1856E-01 | 4.4756E-02 | -1.0774E-01 | -5.4687E-02 | 2.5402E-01 |
| 6 | -6.9852 | -1.7244E-01 | -1.9699E-01 | 1.3154E-02 | 1.0851E-01 | 4.0085E-01 | 3.545E-01 | -6.9144E-01 |
| 7 | 7.9994 | -2.4647E-02 | -1.1745E-01 | 1.0698E-01 | 1.9805E-01 | -1.149E-01 | -3.3437E-01 | 2.7935E-01 |
| 8 | -2.2945 | 8.1814E-02 | 2.1192E-01 | 1.5159E-01 | -1.1544E-01 | -2.8685E-01 | -6.0088E-02 | 1.5552E-01 |
| 9 | -3.1802 | -6.7692E-02 | 1.5557E-01 | 1.126E-02 | -2.0218E-02 | -1.8701E-02 | -2.2946E-02 | 1.7603E-02 |
| 10 | 0 | -3.3676E-02 | -6.4458E-03 | 1.6265E-03 | -5.4859E-03 | -1.5299E-03 | 1.2547E-03 | -2.943E-04 |
| 11 | 0 | 1.1822E-01 | -3.8977E-02 | -1.0349E-03 | 1.2578E-03 | -4.7117E-07 | -7.2437E-05 | 1.0101E-05 |
| 12 | -7.8012 | -7.7249E-02 | 1.2794E-02 | 3.9063E-05 | -8.9439E-05 | -8.2936E-06 | 1.1446E-06 | 0 |
| 13 | -4.0582 | -4.9949E-02 | 8.3323E-03 | -1.0496E-03 | 6.7537E-05 | 9.9365E-07 | -9.2275E-08 | -2.0567E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.166 | mm | 0.0127 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.295 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
