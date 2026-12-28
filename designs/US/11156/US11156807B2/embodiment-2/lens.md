# Miniature camera lens, 6 elements, 3.5 mm, f/1.8

- lens: US11156807B2/embodiment-2
- source: US11156807B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 1.8
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm at f/1.8, with a half field of
41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.319 | air | stop in the patent, stop |
| 2 | 1.672 | 0.347 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.284 | 0.19 | air | 2 in the patent, asphere |
| 4 | 2.163 | 0.22 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.753 | 0.06 | air | 4 in the patent, asphere |
| 6 | 2.555 | 0.514 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -79.708 | 0.367 | air | 6 in the patent, asphere |
| 8 | -50.169 | 0.25 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | 4.643 | 0.2 | air | 8 in the patent, asphere |
| 10 | 62.317 | 1.135 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -0.863 | 0.204 | air | 10 in the patent, asphere |
| 12 | -5.036 | 0.471 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 1.031 | 0.555 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.278 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.98543 | -2.2529E-02 | -1.1065E-03 | -8.0511E-03 | -8.5889E-04 | 0 | 0 | 0 |
| 3 | -4.419 | -8.2102E-03 | 2.7854E-02 | -2.5315E-02 | 1.4788E-02 | 0 | 0 | 0 |
| 4 | 0.42017 | -2.0504E-01 | 1.213E-02 | 4.6396E-02 | -2.7573E-02 | 0 | 0 | 0 |
| 5 | -2.8923 | -1.2009E-01 | -5.0515E-02 | 1.1676E-01 | -5.8137E-02 | 0 | 0 | 0 |
| 6 | 3.7802 | -4.9096E-02 | -5.0786E-02 | -6.8514E-02 | 1.3471E-01 | -1.0905E-01 | 0 | 0 |
| 7 | -62.355 | -4.9025E-02 | -6.9383E-03 | 3.0976E-02 | -2.1892E-01 | 3.4504E-01 | -2.7637E-01 | 8.5752E-02 |
| 8 | 81.924 | -3.504E-01 | 3.3033E-01 | -6.3515E-01 | 6.6343E-01 | -3.1501E-01 | 5.6302E-02 | 0 |
| 9 | -78.658 | -2.6324E-01 | 3.4498E-01 | -5.2208E-01 | 4.5712E-01 | -1.8669E-01 | 2.8159E-02 | 0 |
| 10 | -69.092 | -1.3775E-01 | 2.1445E-01 | -2.6976E-01 | 1.6308E-01 | -4.5381E-02 | 3.9869E-03 | 0 |
| 11 | -3.7703 | -1.3047E-01 | 1.4131E-01 | -1.4293E-01 | 1.0121E-01 | -4.7264E-02 | 1.2672E-02 | -1.3916E-03 |
| 12 | -90 | -7.8016E-03 | -4.0596E-02 | 2.2591E-02 | -4.9194E-03 | 5.0441E-04 | -2.0427E-05 | 0 |
| 13 | -6.0122 | -2.7619E-02 | 2.8689E-03 | 2.2097E-04 | -1.0323E-04 | 4.7465E-06 | 8.8038E-07 | -6.9435E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 3.147 | mm | 0.0629 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
