# Miniature camera lens, 6 elements, 3.414 mm, f/2

- lens: US10871633B2/embodiment-1
- source: US10871633B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.414
- f_number: 2
- half_field_deg: 40.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.414 mm at f/2, with a half field of
40.66 degrees.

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
- Half field: 40.66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.595 | 0.21 | 1.661 / 20.373 | 1 in the patent, element 1, asphere |
| 3 | 1.225 | 0.122 | air | 2 in the patent, asphere |
| 4 | 1.972 | 0.322 | 1.72 / 43.69 | 3 in the patent, element 2, asphere |
| 5 | 4.373 | 0.103 | air | 4 in the patent, asphere |
| 6 | 2.345 | 0.422 | 1.497 / 81.546 | 5 in the patent, element 3, asphere |
| 7 | 12.082 | 0.402 | air | 6 in the patent, asphere |
| 8 | -5.922 | 0.441 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.453 | 0.334 | air | 8 in the patent, asphere |
| 10 | -0.729 | 0.243 | 1.661 / 20.373 | 9 in the patent, element 5, asphere |
| 11 | -1.031 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.508 | 0.946 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.43 | 0.813 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.4063 | -1.3074E-01 | 1.3636E-01 | -1.6499E-01 | -4.6734E-03 | 1.2358E-01 | 7.4173E-02 | -1.3209E-01 |
| 3 | -2.1437 | -1.3058E-01 | 2.1536E-01 | -1.1404E-01 | -3.0048E-01 | 1.6991E-01 | 5.3604E-01 | -5.3829E-01 |
| 4 | 2.1011 | -1.4843E-01 | 1.7113E-01 | -1.2784E-01 | -8.4905E-02 | 1.2608E-02 | 2.2936E-02 | -5.898E-02 |
| 5 | -133.36 | 2.8587E-03 | -1.7554E-02 | 9.3339E-02 | 4.9184E-02 | -2.1931E-01 | -2.2086E-01 | 3.5478E-01 |
| 6 | -0.59957 | -1.6148E-01 | 2.2457E-01 | -1.4049E-01 | -1.9234E-02 | -3.0309E-02 | 1.8653E-02 | 4.3156E-02 |
| 7 | -22.146 | -9.1029E-02 | -4.4823E-02 | -1.6062E-02 | -2.0792E-02 | -2.0517E-02 | 1.5423E-02 | 6.5363E-03 |
| 8 | 32.03 | -1.336E-01 | -4.4366E-02 | -2.123E-02 | -2.7262E-02 | 7.2748E-02 | 9.4948E-02 | -7.5476E-02 |
| 9 | 2.2642 | -8.7188E-02 | 9.6502E-03 | 1.8576E-03 | 2.6078E-03 | 3.6045E-02 | 2.7573E-02 | -3.1518E-02 |
| 10 | -3.7807 | -5.682E-02 | -6.3485E-03 | -7.8016E-03 | 1.3568E-02 | 7.016E-03 | -5.1233E-03 | -4.3899E-03 |
| 11 | -3.3682 | -8.3812E-03 | -1.2228E-02 | 5.0426E-03 | 1.436E-03 | 5.1351E-04 | 6.1706E-04 | -1.1592E-05 |
| 12 | -12.2 | -1.2115E-01 | 1.7069E-02 | 1.3554E-03 | 1.169E-04 | -3.0078E-05 | -2.194E-05 | 2.6407E-06 |
| 13 | -4.9069 | -5.6762E-02 | 1.3519E-02 | -2.3056E-03 | 1.4871E-04 | 2.6983E-06 | -6.3865E-07 | -2.1391E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.414 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.66 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
