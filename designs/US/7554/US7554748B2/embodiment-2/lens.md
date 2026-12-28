# Zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 5

- lens: US7554748B2/embodiment-2
- source: US7554748B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 9
- f_number: 2.8 to 5
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tsinghua University from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 4.5 to 9 mm at f/2.8 to 5, with a half field of 32 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 4.5 | 2.8 | 32 | 4.81 | 4.49 |
| 2 | 6.75 | 4 | 22.5 | 1.6 | 5.77 |
| 3 | 9 | 5 | 17.5 | 0 | 7.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.995 | 0.4 | 1.69673 / 56.42 | element 1 |
| 2 | 2.885 | 1.08 | air |  |
| 3 | 5.901 | 0.67 | 1.58547 / 29.91 | element 2, asphere |
| 4 | 8.661 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.305 | 1.2 | 1.6405 / 60.1 | element 3 |
| 7 | -7.691 | 0.29 | air |  |
| 8 | -1.847 | 0.67 | 1.58547 / 29.91 | element 4, asphere |
| 9 | -4.782 | d9 | air | asphere |
| 10 | infinity | 0.4 | 1.52308 / 58.57 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.89009E-03 | -1.01406E-03 | 2.16546E-04 | -3.89653E-05 |
| 4 | 0 | -9.23171E-03 | 6.94278E-05 | -1.1014065E-04 | -3.40475E-06 |
| 8 | 0 | 9.7394E-02 | -1.2124E-02 | 1.0219E-03 | 3.6711962E-04 |
| 9 | 0 | 8.8499E-02 | -2.64938E-03 | 1.93095E-03 | 5.5377737E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 6.75 | mm | 0.027 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
