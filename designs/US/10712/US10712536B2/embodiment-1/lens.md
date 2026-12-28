# Miniature camera lens, 6 elements, 4.124 mm, f/2.2

- lens: US10712536B2/embodiment-1
- source: US10712536B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.124
- f_number: 2.2
- half_field_deg: 43.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.124 mm at f/2.2, with a half field of
43.19 degrees.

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
- Half field: 43.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop in the patent, stop |
| 2 | 2.1 | 0.423 | 1.5352 / 56.09 | 1 in the patent, element 1, asphere |
| 3 | 12.512 | 0.031 | air | 2 in the patent, asphere |
| 4 | 4.238 | 0.25 | 1.8052 / 25.43 | 3 in the patent, element 2, asphere |
| 5 | 3.396 | 0.344 | air | 4 in the patent, asphere |
| 6 | -4.285 | 0.222 | 1.9229 / 18.9 | 5 in the patent, element 3, asphere |
| 7 | -10.221 | 0.104 | air | 6 in the patent, asphere |
| 8 | 6.104 | 0.511 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -14.118 | 0.692 | air | 8 in the patent, asphere |
| 10 | 11.991 | 0.659 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -2.137 | 0.867 | air | 10 in the patent, asphere |
| 12 | -1.482 | 0.233 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 6.715 | 0.155 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.062427 | 1.1791E-02 | 1.1309E-02 | -1.3361E-02 | 1.5186E-02 | -1.7237E-03 | 1.501E-03 | 1.7698E-03 |
| 3 | -99.478 | 8.5965E-03 | -3.4961E-03 | 2.3826E-02 | 7.8491E-03 | -9.7429E-04 | 2.2761E-03 | 6.8706E-03 |
| 4 | -14.738 | -2.2257E-02 | -9.889E-03 | 1.6051E-02 | 1.4508E-02 | 4.0853E-03 | 1.4362E-05 | -3.4957E-03 |
| 5 | -0.72082 | -6.199E-02 | -1.3006E-02 | -5.0299E-03 | 3.0238E-03 | 8.5471E-03 | 5.173E-03 | -5.7345E-03 |
| 6 | 11.196 | -2.4525E-02 | 5.374E-04 | -1.5033E-02 | 1.8624E-03 | -1.7267E-03 | -3.3065E-03 | 9.1632E-03 |
| 7 | 52.157 | -4.0428E-02 | 4.0688E-02 | 1.5461E-02 | -1.8658E-02 | 1.5531E-03 | -3.3654E-03 | 2.9559E-03 |
| 8 | -16.783 | -1.0537E-01 | 5.343E-02 | -1.5944E-03 | -2.3846E-03 | -1.903E-04 | -2.2566E-04 | 3.1768E-04 |
| 9 | 22.201 | -7.2818E-02 | -6.1107E-03 | -5.0262E-04 | 3.6301E-03 | -2.4459E-04 | 1.8609E-04 | 3.4642E-04 |
| 10 | 5.5729 | -2.4288E-02 | 3.415E-03 | -3.7283E-03 | 3.5578E-04 | -5.4134E-06 | -5.1194E-06 | 2.8067E-06 |
| 11 | -0.338 | 3.0745E-02 | 4.8577E-03 | -1.8482E-03 | 2.7494E-04 | -9.6241E-07 | -4.2113E-07 | -2.4619E-07 |
| 12 | -2.7893 | -4.0164E-02 | 8.0597E-03 | 1.663E-04 | -6.5713E-05 | -6.9238E-06 | 1.1989E-06 | -3.7406E-08 |
| 13 | 3.5434 | -2.7984E-02 | 2.9463E-03 | -2.8211E-04 | 6.7804E-06 | -3.9324E-06 | 7.7932E-07 | -4.3258E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.124 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.19 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
