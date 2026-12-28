# Miniature camera lens, 6 elements, 3.463 mm, f/1.8

- lens: US11391920B2/embodiment-2
- source: US11391920B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.463
- f_number: 1.8
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including six lenses of +−+−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.463 mm at f/1.8, with a half field of 41.6 degrees.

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
- Half field: 41.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.113 | air | stop in the patent, stop |
| 2 | 2.168 | 0.281 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.635 | 0.129 | air | 2 in the patent, asphere |
| 4 | -57.064 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 4.697 | 0.06 | air | 4 in the patent, asphere |
| 6 | 1.328 | 0.571 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 6.957 | 0.3 | air | 6 in the patent, asphere |
| 8 | 5.708 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 3.319 | 0.517 | air | 8 in the patent, asphere |
| 10 | -6.528 | 0.66 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.778 | 0.206 | air | 10 in the patent, asphere |
| 12 | 1.572 | 0.609 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 0.91 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.43 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.3378 | -1.989E-02 | -8.4676E-02 | 4.7939E-02 | -2.8118E-02 | 0 | 0 | 0 |
| 3 | -7.9472 | 6.4458E-02 | -3.8694E-01 | 2.6617E-01 | -6.7476E-02 | 0 | 0 | 0 |
| 4 | -90 | 1.369E-01 | -5.4978E-01 | 6.825E-01 | -3.936E-01 | 8.852E-02 | 0 | 0 |
| 5 | -1.4371 | -1.5978E-01 | -7.2491E-02 | 3.5243E-01 | -3.2298E-01 | 9.4297E-02 | 0 | 0 |
| 6 | -0.025744 | -2.9908E-01 | 3.4713E-01 | -3.9185E-01 | 2.322E-01 | -6.6147E-02 | 0 | 0 |
| 7 | 18.781 | 6.9195E-03 | -3.1073E-02 | 4.8876E-02 | -1.7459E-01 | 1.8479E-01 | -6.5772E-02 | 0 |
| 8 | 18.125 | -2.2532E-01 | -9.4434E-03 | 1.4099E-01 | -2.3795E-01 | 2.3711E-01 | -8.5457E-02 | 0 |
| 9 | 1.5996 | -1.475E-01 | -1.0402E-01 | 3.7719E-01 | -5.309E-01 | 4.3947E-01 | -1.8538E-01 | 3.0114E-02 |
| 10 | -36.783 | 7.0395E-02 | -1.2765E-01 | 1.0503E-01 | -6.66E-02 | 1.9199E-02 | -1.6054E-03 | 0 |
| 11 | -1.7022 | -1.0384E-01 | 2.7365E-01 | -3.9822E-01 | 3.3967E-01 | -1.7251E-01 | 4.6917E-02 | -5.1322E-03 |
| 12 | -12.151 | -1.0487E-01 | 2.0298E-02 | -5.3764E-04 | 8.0256E-04 | -4.1542E-04 | 6.6419E-05 | -3.6105E-06 |
| 13 | -3.6006 | -7.6203E-02 | 2.9088E-02 | -7.9657E-03 | 1.4647E-03 | -1.7308E-04 | 1.1879E-05 | -3.5854E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.463 | mm | 0.0139 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.6 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
