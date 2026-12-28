# Miniature camera lens, 6 elements, 4.274 mm, f/2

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
- f_number: 2
- half_field_deg: 39.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.274 mm at f/2, with a half field of 39.41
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
- Half field: 39.41 degrees.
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

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11479 | -1.7223086E-02 | 6.994325E-03 | -1.809893E-02 | 1.3911086E-02 | -6.874704E-03 | 1.683491E-03 | -4.65E-06 |
| 3 | -5.8335 | -9.1614204E-02 | 2.7337444E-02 | 1.4853619E-02 | -4.290784E-03 | -1.4350451E-02 | 1.1516066E-02 | 1.18878E-04 |
| 4 | -5.4889 | -9.843309E-03 | -2.1147207E-02 | 2.0014255E-02 | 4.5476663E-02 | -7.2264711E-02 | 3.8089888E-02 | -4.0023E-05 |
| 5 | 12.462 | -4.8447741E-02 | -5.4474097E-02 | -2.8296896E-02 | 6.9105526E-02 | -7.71035E-02 | 3.5273354E-02 | -2.231179E-03 |
| 6 | 1345.9 | -7.7768049E-02 | -5.4258119E-02 | -7.565298E-02 | -1.0825169E-02 | 3.3784708E-02 | 3.914625E-03 | 1.932713E-03 |
| 7 | -1101.9 | -2.8626384E-02 | 6.4781225E-02 | -1.5871102E-01 | 1.691923E-01 | -9.5070907E-02 | 2.0199362E-02 | -6.60238E-05 |
| 8 | 2.4181 | 1.4914821E-02 | 6.0375589E-02 | 6.6231188E-02 | -6.2407288E-02 | -1.3036783E-02 | 2.41E-02 | -5.68E-03 |
| 9 | -0.26229 | -8.3933E-04 | -7.6026208E-02 | 1.2992423E-01 | -1.0050355E-01 | 4.0091588E-02 | -4.97E-03 | 5.66E-06 |
| 10 | -20.092 | 7.5977411E-02 | -2.2244929E-01 | 3.7503873E-01 | -4.514053E-01 | 3.09E-01 | -1.11E-01 | 1.61E-02 |
| 11 | -15.165 | -1.0224782E-01 | 2.2229786E-01 | -2.7143102E-01 | 1.76E-01 | -6.47E-02 | 1.26E-02 | -1.01E-03 |
| 12 | -30.201 | -1.0224782E-01 | 3.3224321E-02 | -2.35742E-03 | -2.10897E-04 | 1.91429E-05 | 7.36E-06 | -1.19E-06 |
| 13 | -8.1027 | -1.366457E-01 | 1.7909081E-02 | -3.249706E-03 | 3.39E-04 | -1.86E-05 | 3.84E-07 | -2.19E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.274 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.41 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, aspheric terms.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
