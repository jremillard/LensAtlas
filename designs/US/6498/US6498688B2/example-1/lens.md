# Zoom lens, 10 elements, 1 to 3.762 mm, f/2.64 to 5.34

- lens: US6498688B2/example-1
- source: US6498688B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.762
- f_number: 2.64 to 5.34
- half_field_deg: 31.27 to 8.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 1 to 3.762 mm at f/2.64 to 5.34, with a half field of 31.27
to 8.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.64 | 31.27 | 3.07158 | 0.32105 | 0.349977 |
| 2 | 1.94 | 3.55 | 16.24 | 1.22258 | 1.27394 | 0.350154 |
| 3 | 3.762 | 5.34 | 8.34 | 0.2707 | 3.11948 | 0.350759 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0112 | 0.1578 | 1.804 / 46.58 | element 1 |
| 2 | 1.178 | 0.4126 | air |  |
| 3 | -6.1499 | 0.1335 | 1.804 / 46.58 | element 2 |
| 4 | 3.1539 | 0.0485 | air |  |
| 5 | 2.052 | 0.2791 | 1.84666 / 23.78 | element 3 |
| 6 | 11.35 | d6 | air |  |
| 7 | infinity | 0.2184 | air | stop |
| 8 | 1.3621 | 0.4612 | 1.66547 / 55.18 | element 4, asphere |
| 9 | -1.3047 | 0.1092 | 1.834 / 37.17 | element 5 |
| 10 | -2.9325 | 0.0243 | air |  |
| 11 | 1.178 | 0.2913 | 1.6516 / 58.54 | element 6 |
| 12 | -11.4357 | 0.1456 | 1.801 / 34.96 | element 7 |
| 13 | 0.7642 | 0.085 | air |  |
| 14 | 1.7353 | 0.2913 | 1.801 / 34.96 | element 8 |
| 15 | 1.1012 | 0.4248 | air |  |
| 16 | 1.4143 | 0.3034 | 1.57501 / 41.49 | element 9 |
| 17 | 4.8747 | d17 | air |  |
| 18 | 15.7767 | 0.2427 | 1.60602 / 57.44 | element 10 |
| 19 | -3.3516 | 0.0485 | air | asphere |
| 20 | infinity | 0.3641 | 1.5168 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.793E-02 | -2.41273E-02 | 4.83277E-02 | -6.61716E-02 |
| 19 | -58.8817 | -8.60311E-02 | 2.78699E-01 | -2.51478E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.35 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.94 | mm | 0.00776 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.35 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 3.762 | mm | 0.015 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.35 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
