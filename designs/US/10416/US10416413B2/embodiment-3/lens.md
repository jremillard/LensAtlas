# Miniature camera lens, 6 elements, 4.415 mm, f/2.2

- lens: US10416413B2/embodiment-3
- source: US10416413B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.415
- f_number: 2.2
- half_field_deg: 41.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.415 mm at f/2.2, with a half field of
41.58 degrees.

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
- Half field: 41.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 2.006 | 0.49 | 1.713 / 53.87 | 1 in the patent, element 1, asphere |
| 3 | 7.579 | 0.05 | air | 2 in the patent, asphere |
| 4 | 7.893 | 0.278 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.413 | 0.351 | air | 4 in the patent, asphere |
| 6 | -49.93 | 0.591 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -5.918 | 0.268 | air | 6 in the patent, asphere |
| 8 | -8.807 | 0.305 | 2.1021 / 16.77 | 7 in the patent, element 4, asphere |
| 9 | -16.448 | 0.467 | air | 8 in the patent, asphere |
| 10 | 3.738 | 0.673 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -27.891 | 0.736 | air | 10 in the patent, asphere |
| 12 | -1.413 | 0.251 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.179 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6794 | -1.0173E-03 | -6.1122E-03 | -2.5519E-02 | 3.4775E-03 | -1.0097E-02 | 8.312E-03 | -7.0846E-03 |
| 3 | 6.4257 | -1.2772E-01 | 8.5956E-02 | -3.594E-02 | -3.1629E-02 | 1.0664E-02 | 3.645E-03 | -2.4118E-03 |
| 4 | 30.8 | -1.4297E-01 | 1.9521E-01 | -5.9601E-02 | -3.1484E-02 | 1.0514E-02 | 1.5455E-02 | -8.3346E-03 |
| 5 | 6.2902 | -3.121E-02 | 6.3607E-02 | -2.2128E-02 | 1.9208E-02 | -3.9394E-02 | 3.6821E-02 | -1.0171E-02 |
| 6 | 0 | -7.1541E-02 | -1.7399E-02 | -1.9657E-02 | -9.2735E-03 | 4.8389E-02 | -9.5251E-03 | 7.8035E-03 |
| 7 | -35.804 | -8.3203E-02 | -1.9959E-02 | 1.4746E-02 | 1.0024E-02 | -1.2616E-02 | 9.2646E-03 | -5.0341E-04 |
| 8 | -270.6 | -1.2082E-01 | 8.1065E-02 | -1.3819E-02 | -1.6601E-03 | 1.8409E-03 | -1.2857E-03 | 2.6495E-04 |
| 9 | -193.81 | -1.0016E-01 | 5.7778E-02 | -2.5551E-03 | -2.37E-03 | -3.544E-04 | 1.1394E-04 | 8.6912E-06 |
| 10 | -2.5526 | -7.6819E-02 | -2.1151E-03 | 2.8537E-03 | -1.5432E-03 | 6.0349E-04 | -1.315E-04 | -9.8769E-06 |
| 11 | 0 | 1.3414E-02 | -2.701E-02 | 9.244E-03 | -1.6095E-03 | 1.6078E-04 | -1.6614E-05 | 1.2146E-06 |
| 12 | -1.8047 | 2.2191E-02 | -1.5811E-02 | 5.8205E-03 | -9.8946E-04 | 8.9717E-05 | -4.2293E-06 | 8.2295E-08 |
| 13 | -11.497 | 5.8982E-03 | -8.1577E-03 | 2.6513E-03 | -5.1177E-04 | 5.2692E-05 | -2.6632E-06 | 5.9085E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.415 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.58 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
