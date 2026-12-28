# Miniature camera lens, 6 elements, 3.783 mm, f/2.1

- lens: US10830995B2/embodiment-2
- source: US10830995B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.783
- f_number: 2.1
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.783 mm at f/2.1, with a half field of
38.35 degrees.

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
- Half field: 38.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.076 | air | stop in the patent, stop |
| 2 | 1.8642 | 0.23 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.316 | 0.028 | air | 2 in the patent, asphere |
| 4 | 1.3822 | 0.594 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -77.1378 | 0.541 | air | 4 in the patent, asphere |
| 6 | -6.415 | 0.473 | 1.8081 / 22.76 | 5 in the patent, element 3, asphere |
| 7 | 41.5749 | 0.184 | air | 6 in the patent, asphere |
| 8 | -2.5848 | 0.528 | 1.5449 / 55.93 | 7 in the patent, element 4, asphere |
| 9 | -1.7191 | 0.03 | air | 8 in the patent, asphere |
| 10 | 3.1853 | 0.54 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -9.4498 | 0.759 | air | 10 in the patent, asphere |
| 12 | -2.0434 | 0.23 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.1279 | 0.137 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6522 | -4.3758E-02 | -1.5584E-02 | 1.4601E-02 | -1.1954E-01 | 2.2785E-01 | -2.1959E-01 | 8.1579E-02 |
| 3 | -3.7346 | -8.5391E-03 | 2.0807E-02 | -2.4104E-01 | 3.7703E-01 | -3.6534E-01 | 1.7706E-01 | -2.7503E-02 |
| 4 | -4.8823 | 8.7491E-02 | 5.6403E-03 | -1.1406E-01 | 1.7755E-01 | -7.5041E-02 | -2.0236E-02 | 1.7566E-02 |
| 5 | 92.276 | -3.6802E-02 | -4.7414E-03 | 1.101E-01 | -2.0138E-01 | 3.1396E-01 | -2.4757E-01 | 6.6731E-02 |
| 6 | 29.546 | -1.6979E-01 | -1.0111E-02 | 7.6727E-02 | -3.6904E-02 | -2.0017E-02 | 3.7276E-02 | -2.1838E-02 |
| 7 | 96.698 | -1.271E-01 | 1.467E-02 | 1.8517E-02 | 2.6187E-03 | 3.5918E-04 | -5.0209E-03 | 1.5296E-03 |
| 8 | 2.5573 | 9.8787E-02 | -5.8546E-02 | 1.7426E-02 | 8.8417E-03 | -1.8295E-03 | -3.4247E-03 | 1.4806E-03 |
| 9 | -3.7986 | -6.197E-02 | 2.4645E-02 | -6.5373E-03 | -2.7831E-03 | -6.1168E-04 | 2.0936E-04 | 3.3496E-04 |
| 10 | 1.7506 | -5.0245E-02 | 1.7237E-03 | -2.1648E-03 | -5.9065E-04 | 8.9061E-05 | 7.4396E-05 | -1.376E-05 |
| 11 | 18.558 | 1.201E-02 | -9.4258E-03 | 3.0914E-04 | 2.3924E-04 | 4.1963E-05 | 5.6658E-06 | -9.6191E-07 |
| 12 | -0.83743 | -4.7101E-02 | 1.0018E-02 | 1.4719E-03 | -5.2587E-05 | -2.8104E-05 | -3.5865E-06 | 8.7178E-07 |
| 13 | -6.9005 | -6.0301E-02 | 1.5231E-02 | -1.7957E-03 | -1.4479E-06 | 1.155E-05 | 7.8236E-07 | -1.5891E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.783 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.35 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
