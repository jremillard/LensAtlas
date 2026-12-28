# Miniature camera lens, 6 elements, 3.419 mm, f/2

- lens: US10761301B2/embodiment-2
- source: US10761301B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.419
- f_number: 2
- half_field_deg: 40.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.419 mm at f/2, with a half field of
40.48 degrees.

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
- Half field: 40.475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop in the patent, stop |
| 2 | 2.238 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.592 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.758 | 0.531 | 1.772 / 49.598 | 3 in the patent, element 2, asphere |
| 5 | 12.448 | 0.237 | air | 4 in the patent, asphere |
| 6 | 6.811 | 0.261 | 1.661 / 20.373 | 5 in the patent, element 3, asphere |
| 7 | 7.514 | 0.334 | air | 6 in the patent, asphere |
| 8 | -5.101 | 0.476 | 1.788 / 47.369 | 7 in the patent, element 4, asphere |
| 9 | -2.302 | 0.195 | air | 8 in the patent, asphere |
| 10 | -1.077 | 0.48 | 1.671 / 19.243 | 9 in the patent, element 5, asphere |
| 11 | -1.43 | 0.035 | air | 10 in the patent, asphere |
| 12 | 2.398 | 0.806 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.355 | 0.785 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.8328 | -1.5269E-01 | 5.6509E-02 | -3.95E-02 | -3.0187E-02 | 3.1769E-02 | 6.0138E-02 | -5.3472E-02 |
| 3 | -7.0734 | -1.3986E-01 | 1.8013E-01 | -8.6678E-02 | -2.2423E-01 | 1.3676E-01 | 2.3474E-01 | -1.9063E-01 |
| 4 | 1.0208 | -1.4987E-01 | 2.462E-01 | -1.2612E-01 | -1.8087E-01 | 6.6553E-02 | 2.4243E-01 | -1.9839E-01 |
| 5 | 67.526 | -4.6429E-02 | 4.6965E-02 | 7.1103E-03 | -5.9558E-02 | -2.6391E-03 | -8.0825E-02 | 5.9801E-02 |
| 6 | 43.211 | -1.355E-01 | 4.1595E-03 | 1.9271E-02 | 9.1707E-02 | -2.6813E-01 | 2.3269E-02 | 1.1656E-01 |
| 7 | 21.041 | -9.047E-02 | 1.9971E-02 | 5.2166E-02 | 3.5501E-02 | -4.6893E-02 | -7.8688E-02 | 1.0997E-01 |
| 8 | 0 | -1.4888E-01 | -6.7034E-03 | 4.1116E-03 | 9.5567E-03 | 3.9706E-02 | -1.5128E-02 | -7.5531E-03 |
| 9 | 2.0354 | -1.276E-01 | 4.2395E-02 | 1.5982E-02 | -3.9257E-03 | -2.8515E-03 | 3.9353E-03 | -3.1608E-04 |
| 10 | -4.2643 | -8.1161E-02 | 4.9746E-02 | -1.9708E-02 | -8.1016E-03 | -8.5846E-04 | -3.9816E-05 | 1.6467E-04 |
| 11 | -4.0446 | 6.7164E-02 | -3.7492E-02 | 3.0278E-03 | 1.3535E-03 | 1.9213E-04 | 6.466E-05 | -6.3582E-05 |
| 12 | -10.143 | -1.1936E-01 | 2.0149E-02 | -7.2506E-07 | 4.0186E-05 | -1.2849E-06 | -5.3231E-06 | -1.5342E-06 |
| 13 | -6.4211 | -5.1538E-02 | 1.1714E-02 | -2.447E-03 | 2.7079E-04 | -8.4532E-06 | -1.9909E-06 | 2.0197E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.419 | mm | 0.0137 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.475 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
