# Telephoto lens, 5 elements, 30 mm, f/3

- lens: US11675161B2/embodiment-4
- source: US11675161B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 3
- half_field_deg: 5.54
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 5
elements and 9 aspheric surfaces. The focal length is 30 mm at f/3, with a half field of 5.54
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
- Half field: 5.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 6.026 | 3.142 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | -89.169 | 3.133 | air | 2 in the patent, asphere |
| 4 | -10.591 | 1.115 | 1.5251 / 56.24 | 3 in the patent, element 2, asphere |
| 5 | -4.109 | 0 | air | 4 in the patent, asphere |
| 6 | -4.109 | 1.206 | 1.6614 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | 77.925 | 0.895 | air | 6 in the patent, asphere |
| 8 | -21.103 | 2.65 | 1.544 / 56.04 | 7 in the patent, element 4, asphere |
| 9 | 6.433 | 3.3 | air | 8 in the patent, conic |
| 10 | 11.285 | 2.8 | 1.6614 / 20.41 | 9 in the patent, element 5, asphere |
| 11 | -39.461 | 6.5 | air | 10 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.43724 | 1.3961E-04 | 2.3651E-06 | 6.2005E-08 | 8.8724E-10 | 3.1947E-11 | -8.7008E-13 | -3.5625E-14 |
| 3 | 5.9477 | 1.0358E-04 | 1.7026E-06 | 1.8204E-08 | -2.23E-09 | -2.7295E-11 | 6.9317E-13 | 7.3007E-14 |
| 4 | -9.8797 | 8.7185E-04 | 4.8501E-05 | -2.0825E-07 | -1.4259E-07 | -5.5702E-09 | 2.1283E-10 | 4.6758E-11 |
| 5 | -0.49602 | 4.4708E-03 | 6.2394E-05 | -6.955E-06 | 1.0745E-07 | 4.3503E-08 | 2.0837E-09 | -7.888E-10 |
| 6 | -0.49602 | 4.4708E-03 | 6.2394E-05 | -6.955E-06 | 1.0745E-07 | 4.3503E-08 | 2.0837E-09 | -7.888E-10 |
| 7 | 42.906 | 2.939E-03 | 3.1496E-04 | 2.9038E-05 | 3.3859E-06 | 3.493E-07 | 4.0913E-08 | 4.3568E-09 |
| 8 | 57.462 | -1.7874E-03 | 2.5299E-04 | 5.1993E-05 | 3.4145E-06 | 1.3298E-07 | 1.1532E-08 | 2.3016E-09 |
| 9 | -2.8555 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -11.101 | 1.7742E-03 | -2.7959E-05 | 3.5145E-07 | -4.8891E-08 | 4.59E-09 | 6.9129E-10 | -2.5851E-13 |
| 11 | -32.726 | 4.3432E-04 | 6.2792E-05 | -5.0482E-06 | -2.5652E-08 | 2.0563E-08 | 1.6373E-09 | -1.1317E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.9153E-16 | 9.6543E-17 |
| 3 | 2.5173E-15 | -1.1298E-16 |
| 4 | 6.0155E-13 | -1.6705E-13 |
| 5 | -8.8086E-11 | 9.2811E-12 |
| 6 | -8.8086E-11 | 9.2811E-12 |
| 7 | 7.6746E-10 | 8.0801E-11 |
| 8 | 3.1246E-10 | -2.5809E-11 |
| 9 | 0 | 0 |
| 10 | 2.5702E-12 | -4.9503E-13 |
| 11 | 1.2276E-11 | -1.2536E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 5.54 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
