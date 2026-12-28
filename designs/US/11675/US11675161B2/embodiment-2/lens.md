# Telephoto lens, 5 elements, 30 mm, f/3

- lens: US11675161B2/embodiment-2
- source: US11675161B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 3
- half_field_deg: 5.61
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 5
elements and 8 aspheric surfaces. The focal length is 30 mm at f/3, with a half field of 5.61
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
- Half field: 5.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 9.313 | 4.6 | 1.544 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 32.182 | 4.5 | air | 2 in the patent, asphere |
| 4 | 46.511 | 2.6 | 1.5233 / 54.52 | 3 in the patent, element 2, asphere |
| 5 | -9.261 | 0 | air | 4 in the patent, asphere |
| 6 | -9.261 | 2.45 | 1.6614 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | -45.505 | 1.282 | air | 6 in the patent, asphere |
| 8 | -556.818 | 2.62 | 1.5345 / 57.09 | 7 in the patent, element 4, conic |
| 9 | 5.99 | 3 | air | 8 in the patent, conic |
| 10 | 10.536 | 2.65 | 1.6614 / 20.41 | 9 in the patent, element 5, asphere |
| 11 | 32.515 | 6 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.26905 | 1.239E-04 | -4.0793E-07 | 7.4101E-08 | -1.9388E-09 | -1.9E-11 | 1.7144E-12 | 4.4697E-14 |
| 3 | 39.576 | 2.0479E-04 | -6.0027E-06 | -2.7745E-07 | 5.5842E-09 | 2.3857E-10 | -1.3157E-11 | -2.6315E-13 |
| 4 | -156.84 | 9.8465E-04 | -6.2264E-05 | -3.1369E-07 | 3.3323E-08 | 1.2097E-08 | 3.0786E-10 | -5.0803E-11 |
| 5 | 2.9866 | -3.0438E-03 | 6.2632E-04 | -2.185E-05 | -1.3201E-06 | -8.0429E-09 | 5.0337E-09 | 3.3863E-10 |
| 6 | 2.9866 | -3.0438E-03 | 6.2632E-04 | -2.185E-05 | -1.3201E-06 | -8.0429E-09 | 5.0337E-09 | 3.3863E-10 |
| 7 | 1.6685 | 1.9221E-04 | 8.1303E-05 | -4.2937E-06 | -4.7984E-07 | 1.8992E-08 | 2.0577E-09 | 1.013E-10 |
| 8 | -200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -0.91828 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -2.2992 | -6.3397E-05 | -2.0417E-05 | -1.2604E-06 | 1.2936E-08 | 2.482E-09 | -3.382E-09 | 1.3125E-10 |
| 11 | -97.64 | -1.9434E-04 | -4.1291E-05 | -2.2508E-08 | 3.2923E-08 | -4.445E-08 | 2.6283E-09 | 5.3619E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.5457E-15 | -3.7416E-18 |
| 3 | 3.9615E-14 | -1.6547E-15 |
| 4 | -3.6917E-12 | 2.3018E-13 |
| 5 | 4.9472E-12 | -1.8249E-12 |
| 6 | 4.9472E-12 | -1.8249E-12 |
| 7 | -9.4264E-12 | -3.9022E-13 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 6.3024E-11 | -4.7171E-12 |
| 11 | -4.5544E-11 | 1.9462E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 5.61 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
