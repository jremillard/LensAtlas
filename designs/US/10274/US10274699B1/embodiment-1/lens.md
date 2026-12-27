# Miniature camera lens, 6 elements, 4.274 mm, f/5.71

- lens: US10274699B1/embodiment-1
- source: US10274699B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.274
- f_number: 5.71
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.274 mm at f/5.71.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.793 | air | stop in the patent, stop |
| 2 | 2.539 | 0.605 | 1.5297 / 64.15 | 1 in the patent, element 1, asphere |
| 3 | 3.476 | 0.087 | air | 2 in the patent, asphere |
| 4 | 2.341 | 0.405 | 1.706466 / 70 | 3 in the patent, element 2, asphere |
| 5 | 4.153 | 0.348 | air | 4 in the patent, asphere |
| 6 | -42.369 | 0.381 | 1.657616 / 26.25 | 5 in the patent, element 3, asphere |
| 7 | -41.412 | 0.16 | air | 6 in the patent, asphere |
| 8 | -2.709 | 0.756 | 1.512826 / 70 | 7 in the patent, element 4, asphere |
| 9 | -1.672 | 0.114 | air | 8 in the patent, asphere |
| 10 | -4.718 | 0.381 | 1.625325 / 25 | 9 in the patent, element 5, asphere |
| 11 | -6.4 | 0.271 | air | 10 in the patent, asphere |
| 12 | 2.15 | 0.733 | 1.708435 / 33.95 | 11 in the patent, element 6, asphere |
| 13 | 1.306 | 0.645 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.619 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 |
|---|---|---|---|
| 2 | 0 | 1.1479E-01 | -1.7223086E-02 |
| 3 | 0 | -5.8335E+00 | -9.1614204E-02 |
| 4 | 0 | -5.4889E+00 | -9.843309E-03 |
| 5 | 0 | 1.2462E+01 | -4.8447741E-02 |
| 6 | 0 | 1.3459E+03 | -7.7768049E-02 |
| 7 | 0 | -1.1019E+03 | -2.8626384E-02 |
| 8 | 0 | 2.4181E+00 | 1.4914821E-02 |
| 9 | 0 | -2.6229E-01 | -8.3933E-04 |
| 10 | 0 | -2.0092E+01 | 7.5977411E-02 |
| 11 | 0 | -1.5165E+01 | -1.0224782E-01 |
| 12 | 0 | -3.0201E+01 | -1.0224782E-01 |
| 13 | 0 | -8.1027E+00 | -1.366457E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.274 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
