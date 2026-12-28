# Miniature camera lens, 6 elements, 3.874 mm, f/2.05

- lens: US9746646B2/embodiment-1
- source: US9746646B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.874
- f_number: 2.05
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.874 mm at f/2.05, with a half field
of 41.4 degrees.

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
| 1 | infinity | -0.31 | air | stop in the patent, stop |
| 2 | 1.53995 | 0.586 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 22.07678 | 0.058 | air | 2 in the patent, asphere |
| 4 | 37.19457 | 0.243 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.3846 | 0.373 | air | 4 in the patent, asphere |
| 6 | -58.09431 | 0.238 | 1.6397 / 23.53 | 5 in the patent, element 3, asphere |
| 7 | -92.35499 | 0.08 | air | 6 in the patent, asphere |
| 8 | 4.91476 | 0.366 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | 5.21559 | 0.366 | air | 8 in the patent, asphere |
| 10 | -7.46637 | 0.519 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -1.31277 | 0.51 | air | 10 in the patent, asphere |
| 12 | -2.88094 | 0.418 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 2.42017 | 0.52 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.189 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.33341 | 1.3666E-03 | 2.9702E-02 | -2.1774E-02 | -9.3438E-03 | 1.52E-02 | 1.3663E-02 | -2.5549E-02 |
| 3 | 0 | -2.576E-02 | 1.4567E-02 | 3.6346E-02 | -3.8835E-02 | -5.7498E-02 | 2.441E-03 | 3.58E-02 |
| 4 | -1353.7 | -9.8237E-03 | 3.2261E-02 | 2.2134E-02 | 6.4311E-04 | -4.2221E-02 | -7.0047E-02 | 9.4446E-02 |
| 5 | -2.9129 | 2.441E-02 | 8.8216E-03 | 9.4199E-02 | 3.1828E-02 | -1.0801E-01 | -1.3076E-01 | 1.9366E-01 |
| 6 | -441.28 | -2.3399E-02 | -6.2691E-02 | -2.9843E-02 | 3.2513E-02 | 4.9103E-02 | 2.2515E-02 | -5.1583E-02 |
| 7 | 4841.7 | -2.6769E-02 | -7.133E-02 | 5.2181E-03 | 3.6132E-02 | 2.1292E-02 | -2.2877E-04 | -1.1071E-02 |
| 8 | 0 | -1.3306E-01 | 1.0505E-02 | 1.0562E-02 | 5.7542E-03 | 2.2628E-03 | -4.7011E-04 | -1.2293E-03 |
| 9 | 0 | -1.0952E-01 | 1.2147E-02 | 4.905E-03 | -1.6616E-03 | -8.6107E-04 | 7.5762E-05 | 1.4271E-04 |
| 10 | 7.3469 | -1.8669E-02 | -1.2579E-02 | 2.0484E-03 | -1.7373E-03 | 9.7874E-05 | 1.9435E-04 | 1.2021E-05 |
| 11 | -3.7865 | -3.5819E-02 | 1.7662E-02 | -1.1281E-03 | -6.2566E-05 | -7.5645E-05 | -4.2074E-06 | 2.8034E-06 |
| 12 | 0 | -2.2345E-05 | 4.0238E-03 | 5.8035E-05 | -2.8897E-05 | -2.016E-06 | 5.95E-08 | 4.9453E-08 |
| 13 | -19.599 | -2.7118E-02 | 4.0662E-03 | -7.5953E-04 | 3.2209E-05 | 1.5758E-06 | 6.4623E-08 | 2.7787E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.874 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.012 | mm | 0.0241 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.791 | mm | 0.0463 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -245.459 | mm | 1.96 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 109.613 | mm | 0.877 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.891 | mm | 0.0231 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.392 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.4 deg | 3.475 | mm | 0.0695 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
