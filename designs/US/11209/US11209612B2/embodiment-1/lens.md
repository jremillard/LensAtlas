# Wide-angle lens, 6 elements, 3.072 mm, f/2.1

- lens: US11209612B2/embodiment-1
- source: US11209612B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.072
- f_number: 2.1
- half_field_deg: 46.57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 3.072 mm at f/2.1, with a half field of 46.57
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
- Half field: 46.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 5.398 | 0.249 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | -85.592 | 0.082 | air | 2 in the patent, asphere |
| 4 | -6.709 | 0.337 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -3.082 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.38 | 0.3 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.287 | 0.396 | air | 6 in the patent, asphere |
| 8 | -5.407 | 0.455 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.701 | 0.282 | air | 8 in the patent, asphere |
| 10 | -0.748 | 0.343 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.256 | 0.076 | air | 10 in the patent, asphere |
| 12 | 0.939 | 0.724 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.021 | 1.067 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -9.3077E-02 | 4.908E-02 | -1.7365E-02 | -4.999E-02 | 4.5656E-02 | -1.0329E-03 | 0 |
| 3 | 0 | -5.3381E-02 | 1.241E-01 | 9.4035E-02 | -1.8738E-01 | 5.9782E-02 | -1.2305E-02 | 0 |
| 4 | 0 | 4.6785E-02 | 9.6606E-03 | -2.8129E-03 | -1.2229E-02 | 0 | 0 | 0 |
| 5 | 0 | -1.0571E-01 | 7.2786E-02 | -3.5759E-01 | 6.3689E-01 | -1.1674E-01 | -7.2896E-01 | 5.6265E-01 |
| 6 | -9.2951 | -8.6469E-02 | -7.7631E-02 | 6.9722E-02 | -2.8625E-01 | 2.0359E-01 | 8.6771E-01 | -1.0864E+00 |
| 7 | -2.7898 | -5.7776E-02 | -1.0827E-01 | 2.2664E-02 | -1.1529E-01 | 3.4022E-01 | -3.641E-01 | 1.1409E-01 |
| 8 | 0 | -9.9309E-02 | 8.71E-02 | 1.5457E-02 | -3.9256E-02 | -1.1761E-02 | 4.9754E-02 | 3.7119E-04 |
| 9 | 0.87429 | -6.1045E-02 | 7.0508E-02 | 1.4956E-02 | -1.2E-02 | -6.2599E-04 | -3.7609E-03 | 2.9684E-02 |
| 10 | -4.7347 | -3.5695E-03 | -1.1224E-02 | -1.5932E-02 | -6.9914E-03 | -3.0483E-03 | 6.8334E-03 | -7.6643E-03 |
| 11 | -4.9576 | 2.7707E-02 | -7.4717E-03 | -1.2328E-03 | -1.4575E-03 | -2.5418E-04 | 2.0998E-04 | 1.5524E-04 |
| 12 | -4.6631 | -5.8865E-02 | 4.0435E-03 | 2.444E-04 | 1.8033E-05 | 2.6965E-06 | -2.2966E-07 | -1.172E-07 |
| 13 | -3.5652 | -3.9891E-02 | 5.2165E-03 | -5.3783E-04 | 1.3842E-05 | 8.3354E-07 | -7.4245E-09 | -2.6575E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.072 | mm | 0.0123 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 46.57 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
