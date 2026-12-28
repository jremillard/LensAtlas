# Zoom lens, 7 elements, 28.02 to 12.25 mm, f/3.81 to 2.77

- lens: US11762178B2/embodiment-2
- source: US11762178B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.02 to 12.25
- f_number: 3.81 to 2.77
- half_field_deg: 5.55 to 12.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Zoom lens group". It has 7 elements
and 2 aspheric surfaces. The focal length is 28.02 to 12.25 mm at f/3.81 to 2.77, with a half field
of 5.55 to 12.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 |
|---|---|---|---|---|---|---|
| 1 | 28.02 | 3.81 | 5.55 | 0.03 | 5.77 | 5.76 |
| 2 | 16.37 | 3.34 | 9.55 | 6.88 | 3.7 | 0.98 |
| 3 | 12.25 | 2.77 | 12.85 | 10.75 | 0.54 | 0.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.9533 | 10 | 1.52 / 64.2 | element 1 |
| 2 | -154.246 | 0.6 | air |  |
| 3 | -14.1402 | 1 | 1.63 / 62.4 | element 2 |
| 4 | 71.9797 | d4 | air |  |
| 5 | 7.3617 | 4.22 | 1.76 / 50.1 | element 3, stop |
| 6 | -49.717 | 0.5405 | air |  |
| 7 | 16.4368 | 0.8408 | 1.67 / 20.4 | element 4, asphere |
| 8 | 5.988 | d8 | air | asphere |
| 9 | 15.167 | 1.8982 | 1.69 / 42 | element 5 |
| 10 | -7.6371 | 0.6 | 1.57 / 69.1 | element 6 |
| 11 | 6320.196 | d11 | air |  |
| 12 | -19.9598 | 1.3 | 1.92 / 21.5 | element 7 |
| 13 | -1433.7 | 11.9393 | air |  |
| 14 | infinity | 0.21 | 1.52 / 64.2 |  |
| 15 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | -2.39E-03 | 6.8623E-05 | -1.3503E-06 | 6.436E-09 | -2.75E-10 | 5.5339E-12 | -3.1488E-13 |
| 8 | 0 | -1.92E-03 | 9.1762E-05 | -3.0886E-07 | -9.8462E-09 | 5.5977E-10 | -9.2928E-12 | 5.1821E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.02 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 5.55 deg, position 1 | 2.72 | mm | 0.0544 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 16.37 | mm | 0.0655 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.55 deg, position 2 | 2.72 | mm | 0.0544 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 12.25 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.85 deg, position 3 | 2.72 | mm | 0.0544 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
