# Zoom lens, 4 elements, 3.8 to 10.6 mm, f/2.8 to 5.4

- lens: US7768716B2/data-4
- source: US7768716B2
- example: Numerical Data 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 10.6
- f_number: 2.8 to 5.4
- half_field_deg: 31.8 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic equipment
using the same". It has 4 elements and 8 aspheric surfaces. The focal length is 3.8 to 10.6 mm at
f/2.8 to 5.4, with a half field of 31.8 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 |
|---|---|---|---|---|---|
| 1 | 3.8 | 2.8 | 31.8 | 5.88 | 0.56 |
| 2 | 5 | 3.3 | 24.1 | 4.15 | 1.6 |
| 3 | 10.6 | 5.4 | 12.2 | 1.21 | 6.51 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.951 | 0.5 | 1.497 / 81.54 | element 1, asphere |
| 2 | 9.24 | d2 | air | asphere |
| 3 | infinity | 0.3 | air | stop |
| 4 | 2.042 | 1.32 | 1.52542 / 55.78 | element 2, asphere |
| 5 | -3.427 | 0.23 | air | asphere |
| 6 | -97.277 | 1.08 | 1.60687 / 27.03 | element 3, asphere |
| 7 | 1.561 | d7 | air | asphere |
| 8 | -65.86 | 1.07 | 1.52542 / 55.78 | element 4, asphere |
| 9 | -4.157 | 2.05 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.7471 | -1.4226E-03 | 6.5133E-04 | -4.6454E-05 | 8.7004E-07 |
| 2 | -8.0216 | -3.3136E-03 | 1.2213E-03 | -8.1474E-05 | 3.7344E-07 |
| 4 | 0.4278 | -1.3528E-02 | -1.1334E-03 | -1.6795E-03 | -1.0532E-03 |
| 5 | -0.3099 | 1.7843E-02 | 6.9048E-04 | -9.8864E-03 | 2.6979E-03 |
| 6 | 0 | -3.6225E-02 | 1.1625E-02 | -1.6419E-02 | 5.0282E-03 |
| 7 | -0.6338 | -4.2511E-02 | 2.554E-02 | -4.8808E-03 | 1.7965E-04 |
| 8 | 0 | 1.1036E-02 | -1.7247E-03 | -1.9329E-05 | 1.4789E-05 |
| 9 | -6.0409 | 6.0114E-03 | -1.7213E-03 | -4.3832E-07 | 1.2409E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.8 deg, position 1 | 2.25 | mm | 0.045 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 5 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.1 deg, position 2 | 2.25 | mm | 0.045 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 10.6 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.2 deg, position 3 | 2.25 | mm | 0.045 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
