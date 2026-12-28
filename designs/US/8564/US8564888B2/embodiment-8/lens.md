# Zoom lens, 7 elements, 4.57 to 12.89 mm, f/3.14 to 5.18

- lens: US8564888B2/embodiment-8
- source: US8564888B2
- example: Numerical Embodiment 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.57 to 12.89
- f_number: 3.14 to 5.18
- half_field_deg: 36.42 to 12.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable power optical system and image pickup
apparatus having the same". It has 7 elements and 8 aspheric surfaces. The focal length is 4.57 to
12.89 mm at f/3.14 to 5.18, with a half field of 36.42 to 12.49 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.57 | 3.137 | 36.416 | 4.231 | 0.758 | 2.057 |
| 2 | 7.64 | 4.383 | 20.855 | 2.167 | 0.721 | 4.157 |
| 3 | 12.89 | 5.181 | 12.489 | 0.172 | 1.542 | 5.332 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.6531 | 0.5 | 1.58913 / 61.14 | element 1, asphere |
| 2 | 9.8 | 0.25 | 1.63494 / 23.22 | element 2 |
| 3 | 16.8078 | d3 | air | asphere |
| 4 | 2.9908 | 0.911 | 1.85135 / 40.1 | element 3, asphere |
| 5 | -31.7144 | 0.1 | air | asphere |
| 6 | infinity | 0.1518 | air | stop |
| 7 | 6.6515 | 0.75 | 1.76802 / 49.24 | element 4, asphere |
| 8 | -4.5 | 0.4 | 1.84666 / 23.78 | element 5 |
| 9 | 4.8113 | d9 | air | asphere |
| 10 | 44.8931 | 0.5 | 1.81474 / 37.03 | element 6 |
| 11 | 3.8464 | d11 | air | asphere |
| 12 | -32.1035 | 1.3 | 1.82114 / 24.06 | element 7 |
| 13 | -4 | 0.4217 | air | asphere |
| 14 | infinity | 0.3796 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1 | -3.19351E-03 | 2.6342E-04 | 1.16363E-05 |
| 3 | -1 | -2.77149E-03 | 2.14794E-04 | 5.18982E-05 |
| 4 | -1 | 1.88539E-03 | 3.55638E-04 | 0 |
| 5 | -1 | 5.68662E-03 | -7.24378E-04 | 0 |
| 7 | 0 | 1.78188E-02 | -8.88828E-04 | 0 |
| 9 | 11.588 | 2.35797E-02 | -1.00377E-04 | 1.61425E-04 |
| 11 | 0 | -1.32598E-03 | 2.94203E-04 | -3.40185E-04 |
| 13 | -1 | 5.47362E-03 | -6.78501E-04 | 2.75097E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.57 | mm | 0.0183 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.962 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.416 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 7.64 | mm | 0.0306 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.962 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 12.89 | mm | 0.0516 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.962 | mm | 0.00645 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
