# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11372205B2/embodiment-3
- source: US11372205B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm at f/1.8, with a half field of
41.5 degrees.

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
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.232 | air | stop in the patent, stop |
| 2 | 1.838 | 0.262 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.027 | 0.06 | air | 2 in the patent, asphere |
| 4 | 1.91 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.38 | 0.06 | air | 4 in the patent, asphere |
| 6 | 1.575 | 0.687 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 149.193 | 0.347 | air | 6 in the patent, asphere |
| 8 | 49.801 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 4.878 | 0.254 | air | 8 in the patent, asphere |
| 10 | -32.242 | 1.099 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -0.947 | 0.196 | air | 10 in the patent, asphere |
| 12 | -35.3 | 0.451 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.968 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.36 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20924 | 1.8358E-02 | -5.7825E-02 | 2.4016E-02 | -1.1416E-02 | 0 | 0 | 0 |
| 3 | -2.8227 | 9.3216E-02 | -3.8141E-01 | 3.3432E-01 | -8.2513E-02 | 0 | 0 | 0 |
| 4 | 1.2118 | -1.4992E-01 | -8.9183E-02 | -1.6108E-02 | 3.0228E-01 | -2.5435E-01 | 6.2206E-02 | 0 |
| 5 | -2.0059 | -2.5254E-01 | 2.1535E-01 | -1.99E-02 | -5.1953E-02 | 0 | 0 | 0 |
| 6 | -6.9071 | -4.6304E-03 | -2.376E-04 | 1.1086E-02 | -4.5488E-04 | -3.9104E-02 | 0 | 0 |
| 7 | -10 | -6.4728E-02 | 3.4713E-02 | -1.6064E-01 | 1.88E-01 | -1.3212E-01 | 3.8229E-02 | 0 |
| 8 | 10 | -3.3515E-01 | 3.429E-01 | -6.37E-01 | 6.3918E-01 | -2.6087E-01 | 2.8439E-02 | 0 |
| 9 | -3.3403 | -3.0919E-01 | 4.0553E-01 | -5.8159E-01 | 5.3579E-01 | -2.3504E-01 | 3.8209E-02 | 0 |
| 10 | 25 | -1.0903E-01 | 1.3248E-01 | -1.8004E-01 | 1.0791E-01 | -2.36E-02 | 0 | 0 |
| 11 | -4.0707 | -1.2841E-01 | 1.072E-01 | -9.8712E-02 | 6.6028E-02 | -3.1077E-02 | 9.096E-03 | -1.1108E-03 |
| 12 | -1.7622 | -6.5272E-02 | -7.3911E-03 | 1.4737E-02 | -4.1978E-03 | 5.1507E-04 | -2.4592E-05 | 0 |
| 13 | -5.2077 | -5.6278E-02 | 1.999E-02 | -5.6022E-03 | 1.1163E-03 | -1.4849E-04 | 1.1543E-05 | -3.8679E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.5 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
