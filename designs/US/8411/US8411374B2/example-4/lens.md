# Miniature camera lens, 5 elements, 4.28 mm

- lens: US8411374B2/example-4
- source: US8411374B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.28 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.838 | 0.74 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -5.678 | 0.05 | air | asphere |
| 4 | 12 | 0.34 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 1.663 | 0.38 | air | asphere |
| 6 | 6.878 | 0.5 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -46.847 | 0.46 | air | asphere |
| 8 | -2.348 | 0.57 | 1.53368 / 55.9 | element 4, asphere |
| 9 | -1.027 | 0.48 | air | asphere |
| 10 | -5.836 | 0.35 | 1.53368 / 55.9 | element 5, asphere |
| 11 | 1.964 | 0.46 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.5 | 2.21594E-02 | -1.13509E-02 | 1.48134E-02 | 0 | 0 |
| 3 | -150.399 | 4.20523E-03 | 5.46571E-02 | -2.96955E-02 | 0 | 0 |
| 4 | -396.79 | -3.21244E-02 | 9.03092E-02 | -5.34768E-02 | -7.91713E-03 | 0 |
| 5 | 0.792 | -1.88389E-01 | 1.6814E-01 | -9.11864E-02 | 3.25383E-03 | 0 |
| 6 | -92.351 | -3.86816E-02 | -3.58225E-02 | 2.47229E-02 | 7.34111E-03 | 0 |
| 7 | -428.024 | -5.04841E-02 | 3.44267E-02 | -6.34054E-02 | 2.7561E-02 | 0 |
| 8 | 1.65 | -3.50311E-02 | 1.31496E-01 | -7.22487E-02 | 1.72453E-02 | 3.93877E-04 |
| 9 | -1.13 | 7.91528E-02 | -2.63691E-02 | 2.30917E-02 | -2.36473E-03 | -1.02213E-03 |
| 10 | 0.435 | 2.45806E-02 | -2.52262E-02 | 4.7992E-03 | 1.5911E-04 | -7.18346E-05 |
| 11 | -11.491 | -3.64367E-02 | 4.92305E-03 | -1.90292E-03 | 3.02521E-04 | -1.90752E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
