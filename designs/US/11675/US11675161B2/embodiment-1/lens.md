# Telephoto lens, 5 elements, 30 mm, f/3

- lens: US11675161B2/embodiment-1
- source: US11675161B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 3
- half_field_deg: 5.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 5
elements and 8 aspheric surfaces. The focal length is 30 mm at f/3, with a half field of 5.6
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
- Half field: 5.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 7.678 | 4.6 | 1.544 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 79.235 | 4.021 | air | 2 in the patent, asphere |
| 4 | -29.068 | 1.285 | 1.5233 / 54.52 | 3 in the patent, element 2, asphere |
| 5 | -4.961 | 0 | air | 4 in the patent, asphere |
| 6 | -4.961 | 2.45 | 1.6614 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | -38.614 | 0.908 | air | 6 in the patent, asphere |
| 8 | -23.75 | 2.62 | 1.5345 / 57.09 | 7 in the patent, element 4, conic |
| 9 | 6.412 | 2.63 | air | 8 in the patent, conic |
| 10 | 9.062 | 2.65 | 1.6614 / 20.41 | 9 in the patent, element 5, asphere |
| 11 | 72.144 | 6 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24354 | 4.9259E-05 | 4.7667E-07 | 1.6266E-08 | -5.0867E-10 | -2.4474E-12 | 3.7757E-14 | 2.8887E-15 |
| 3 | 110.19 | 4.3951E-05 | -1.386E-06 | -4.1577E-08 | -1.7008E-09 | -3.7469E-12 | 1.6654E-13 | -1.2155E-14 |
| 4 | -18.514 | -2.7341E-04 | -1.213E-05 | 8.1971E-08 | -4.2784E-08 | 4.6467E-10 | 6.7316E-11 | 4.8193E-12 |
| 5 | -0.36273 | 1.4706E-03 | -3.1465E-05 | -5.8927E-07 | 1.5186E-07 | -1.0398E-08 | 6.2989E-14 | 1.1965E-15 |
| 6 | -0.36273 | 1.4706E-03 | -3.1465E-05 | -5.8927E-07 | 1.5186E-07 | -1.0398E-08 | 6.2989E-14 | 1.1965E-15 |
| 7 | -71.477 | 5.1337E-04 | -3.8152E-06 | -4.9232E-07 | -3.4974E-08 | 8.8262E-09 | -7.2552E-10 | -6.1913E-15 |
| 8 | 33.17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | -1.5254 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1.502 | -1.0503E-04 | -1.366E-05 | 7.7478E-08 | -2.4102E-08 | -5.1442E-10 | -4.4341E-10 | 1.2467E-11 |
| 11 | -40.827 | -4.0875E-04 | -8.7948E-06 | -1.4372E-06 | 5.887E-08 | 1.3012E-10 | -1.6007E-11 | -4.2627E-11 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.1003E-16 | -4.4343E-18 |
| 3 | -1.4512E-16 | -5.6567E-18 |
| 4 | 1.2936E-13 | -3.1561E-14 |
| 5 | 2.1613E-16 | 6.0487E-18 |
| 6 | 2.1613E-16 | 6.0487E-18 |
| 7 | -7.3682E-16 | 2.0815E-16 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 9.8336E-13 | -6.3991E-14 |
| 11 | -2.2183E-12 | 3.0694E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 5.6 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
