# Miniature camera lens, 6 elements, 4.341 mm, f/2.2

- lens: US10451839B2/embodiment-3
- source: US10451839B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.341
- f_number: 2.2
- half_field_deg: 41.63
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.341 mm at f/2.2, with a half field of
41.63 degrees.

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
- Half field: 41.635 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.88 | 0.688 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 5.254 | 0.078 | air | 2 in the patent, asphere |
| 4 | 5.549 | 0.273 | 2.1019 / 16.79 | 3 in the patent, element 2, asphere |
| 5 | 3.644 | 0.306 | air | 4 in the patent, asphere |
| 6 | -78.618 | 0.555 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -4.75 | 0.258 | air | 6 in the patent, asphere |
| 8 | -5.472 | 0.187 | 1.7174 / 29.52 | 7 in the patent, element 4, asphere |
| 9 | -5.87 | 0.399 | air | 8 in the patent, asphere |
| 10 | 2.84 | 0.45 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -32.497 | 0.825 | air | 10 in the patent, asphere |
| 12 | -1.328 | 0.2 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -9.146 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.421 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17511 | 1.3248E-02 | -9.8044E-03 | -2.4849E-04 | 1.32E-02 | -7.7038E-03 | 4.4483E-03 | -2.0458E-03 |
| 3 | 19.371 | -1.4227E-01 | 1.265E-01 | -2.9023E-02 | -2.9353E-02 | 1.6368E-02 | 1.4226E-02 | 1.1418E-03 |
| 4 | 22.462 | -1.4462E-01 | 1.5557E-01 | -6.0086E-02 | -2.0341E-02 | 1.2632E-02 | 1.2558E-02 | -5.4695E-03 |
| 5 | 4.548 | -6.7149E-02 | 9.5063E-02 | -2.5506E-02 | 1.0054E-02 | -4.2616E-02 | 3.885E-02 | -8.6762E-03 |
| 6 | 0 | -6.9224E-02 | 4.403E-04 | -6.8589E-05 | -1.3525E-02 | 2.3903E-02 | -2.4674E-02 | 1.4212E-02 |
| 7 | 1.6539 | -7.2247E-02 | -1.5486E-02 | 2.032E-03 | 2.0733E-03 | -1.2995E-02 | 9.8902E-03 | -2.284E-03 |
| 8 | -55.092 | -1.2364E-01 | 7.0597E-02 | -1.4071E-02 | -1.0321E-04 | 2.5042E-03 | -1.2722E-03 | 1.7113E-04 |
| 9 | -1.4538 | -1.2278E-01 | 6.0533E-02 | -9.4453E-04 | -2.154E-03 | -3.37E-04 | 1.1709E-04 | 4.163E-06 |
| 10 | -1.1449 | -6.0821E-02 | -7.9765E-04 | -4.7511E-04 | -9.2076E-04 | 5.9007E-04 | -1.9339E-04 | 2.1327E-05 |
| 11 | -2586.1 | 3.3329E-02 | -3.191E-02 | 9.0212E-03 | -1.5413E-03 | 1.7983E-04 | -1.578E-05 | 7.7209E-07 |
| 12 | -1.6399 | 2.1543E-02 | -1.5729E-02 | 5.8188E-03 | -9.8932E-04 | 8.9973E-05 | -4.168E-06 | 9.3697E-08 |
| 13 | -281.25 | 5.805E-03 | -8.3591E-03 | 2.6449E-03 | -5.1176E-04 | 5.2753E-05 | -2.6571E-06 | 5.8409E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.341 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.635 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
