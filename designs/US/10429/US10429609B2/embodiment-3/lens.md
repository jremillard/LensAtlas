# Telephoto lens, 17 elements, 392.56 mm, f/2.9

- lens: US10429609B2/embodiment-3
- source: US10429609B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.56
- f_number: 2.9
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus including the same". It has 17 elements with spherical surfaces only. The focal length is
392.56 mm at f/2.9, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 178.783 | 15.2 | 1.5927 / 35.3 | element 1 |
| 2 | 1415.744 | 124.89 | air |  |
| 3 | 108.327 | 15.15 | 1.43387 / 95.1 | element 2 |
| 4 | -192.136 | 0.15 | air |  |
| 5 | -197.207 | 3 | 1.85478 / 24.8 | element 3 |
| 6 | 76.176 | 0.15 | air |  |
| 7 | 73.738 | 12.64 | 1.43387 / 95.1 | element 4 |
| 8 | 13386.147 | 11.63 | air |  |
| 9 | 86.704 | 5.89 | 1.89286 / 20.4 | element 5 |
| 10 | 159.733 | 33.1 | air |  |
| 11 | 69.154 | 2.3 | 1.65412 / 39.7 | element 6 |
| 12 | 45.945 | 1.53 | air |  |
| 13 | 55.402 | 8.24 | 1.66672 / 48.3 | element 7 |
| 14 | 2426.623 | 3 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 174.74 | 2 | 1.90366 / 31.3 | element 8 |
| 17 | 37.347 | 4.13 | 1.497 / 81.5 | element 9 |
| 18 | 52.89 | 15.51 | air |  |
| 19 | 87.342 | 4.14 | 1.84666 / 23.8 | element 10 |
| 20 | 403.419 | 1.07 | air |  |
| 21 | 95.943 | 4.24 | 1.85478 / 24.8 | element 11 |
| 22 | -94.709 | 1.5 | 1.76385 / 48.5 | element 12 |
| 23 | 38.328 | 6.23 | air |  |
| 24 | -80.394 | 1.5 | 1.76385 / 48.5 | element 13 |
| 25 | 109.369 | 3.26 | air |  |
| 26 | 72.385 | 12.53 | 1.673 / 38.1 | element 14 |
| 27 | -32.147 | 1.7 | 1.59522 / 67.7 | element 15 |
| 28 | -300.12 | 0.15 | air |  |
| 29 | 144.097 | 9.42 | 1.85478 / 24.8 | element 16 |
| 30 | -34.206 | 2 | 1.89286 / 20.4 | element 17 |
| 31 | 1892.91 | 0.16 | air |  |
| 32 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 33 | infinity | 61.34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.56 | mm | 1.57 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 61.34 | mm | 0.245 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 3.15 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
