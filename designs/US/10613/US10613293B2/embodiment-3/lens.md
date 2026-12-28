# Miniature camera lens, 6 elements, 4.048 mm, f/2.2

- lens: US10613293B2/embodiment-3
- source: US10613293B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.048
- f_number: 2.2
- half_field_deg: 44.16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.048 mm at f/2.2, with a half field of
44.16 degrees.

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
- Half field: 44.16 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop in the patent, stop |
| 2 | 2.061 | 0.442 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 17.325 | 0.06 | air | 2 in the patent, asphere |
| 4 | 4.375 | 0.24 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 2.99 | 0.35 | air | 4 in the patent, asphere |
| 6 | -7.009 | 0.22 | 1.8929 / 20.36 | 5 in the patent, element 3, asphere |
| 7 | -17.617 | 0.098 | air | 6 in the patent, asphere |
| 8 | 13.594 | 0.621 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -37.537 | 0.546 | air | 8 in the patent, asphere |
| 10 | 6.205 | 0.749 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.911 | 0.821 | air | 10 in the patent, asphere |
| 12 | -1.695 | 0.215 | 1.7292 / 54.68 | 11 in the patent, element 6, asphere |
| 13 | 7.353 | 0.117 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.037937 | -4.1203E-03 | 5.5916E-03 | -2.812E-02 | 1.0047E-02 | 5.667E-03 | -1.032E-02 | 2.6084E-04 |
| 3 | -99.455 | 2.386E-03 | -2.9836E-02 | 3.0536E-03 | 3.2636E-03 | 1.0266E-03 | -5.9498E-03 | -2.9198E-04 |
| 4 | 2.0003 | -7.5264E-03 | -1.8991E-02 | 1.2113E-02 | 9.241E-03 | -3.0385E-04 | -9.8917E-04 | -9.7066E-04 |
| 5 | 0.20574 | -1.9976E-02 | -8.8681E-03 | -8.9545E-03 | -9.4447E-04 | 2.0891E-03 | 1.1818E-03 | -4.1956E-03 |
| 6 | 14.729 | -1.5355E-02 | -2.1853E-02 | -5.1752E-03 | -2.1101E-03 | -2.9217E-03 | -2.7111E-04 | 2.4499E-03 |
| 7 | 100.46 | -1.3891E-02 | 1.3391E-02 | 6.9946E-03 | 7.7284E-04 | 3.2189E-04 | -8.407E-05 | 1.5599E-04 |
| 8 | -156.9 | -8.6213E-02 | 3.7657E-02 | -1.7595E-03 | 5.3891E-05 | 5.467E-04 | -1.6263E-04 | -2.1604E-04 |
| 9 | 0 | -8.786E-02 | 1.0291E-03 | -2.4255E-03 | 1.6227E-03 | -8.3772E-04 | -9.9209E-05 | 1.8057E-04 |
| 10 | -3.5268 | -2.7592E-02 | 4.7536E-03 | -2.8054E-03 | 1.9899E-04 | -1.8772E-05 | 2.9145E-06 | 8.0328E-07 |
| 11 | -0.45782 | 4.4288E-02 | 2.5754E-03 | -1.6713E-03 | 2.0699E-04 | 2.8607E-05 | -6.9768E-06 | 3.5568E-07 |
| 12 | -3.5598 | -3.4898E-02 | 6.6522E-03 | 1.2504E-04 | -6.1729E-05 | -4.4311E-06 | 8.159E-07 | -1.9071E-08 |
| 13 | 4.2621 | -3.3938E-02 | 3.9698E-03 | -2.5996E-04 | -2.2858E-07 | -4.0715E-06 | 8.365E-07 | -4.3727E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.048 | mm | 0.0162 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.16 deg | 3.918 | mm | 0.0784 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
