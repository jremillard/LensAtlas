# Zoom lens, 8 elements, 18.5 to 53.5 mm, f/3.6 to 5.76

- lens: US7800835B2/embodiment-4
- source: US7800835B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.5
- f_number: 3.6 to 5.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup device". It has 8
elements and 2 aspheric surfaces. The focal length is 18.5 to 53.5 mm at f/3.6 to 5.76. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | not given | 41.6817 | 37.04304 |
| 2 | 31.52 | 4.6 | not given | 16.9231 | 50.802138 |
| 3 | 53.5 | 5.76 | not given | 2.47 | 74.029818 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.9988 | 1.7 | 1.7725 / 49.6 | element 1 |
| 2 | 17.9114 | 2.7388 | air |  |
| 3 | 18.4919 | 2 | 1.529962 / 55.8 | element 2, asphere |
| 4 | 12.2427 | 9.5136 | air | conic |
| 5 | 25.785 | 3.1109 | 1.846663 / 23.7 | element 3 |
| 6 | 38.3592 | d6 | air |  |
| 7 | 19.6539 | 3.7853 | 1.603111 / 60.6 | element 4 |
| 8 | -508.0815 | 3.0222 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | 22.2449 | 3.607 | 1.487489 / 70.4 | element 5 |
| 11 | -21.6354 | 1 | 1.834001 / 37.3 | element 6 |
| 12 | 25.9142 | 1.7543 | air |  |
| 13 | 733.9116 | 1 | 1.529962 / 55.8 | element 7 |
| 14 | -81.3911 | 2.6716 | air | asphere |
| 15 | -25.727 | 2 | 1.516798 / 64.1 | element 8 |
| 16 | -15.0183 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.89E-05 | 1.7906E-08 | -9.8843E-11 | 1.5008E-13 |
| 4 | -1.0139 | 0 | 0 | 0 | 0 |
| 14 | 0 | 5.8947E-05 | -4.7675E-09 | 2.3015E-09 | -1.2841E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 31.52 | mm | 0.126 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 53.5 | mm | 0.214 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
