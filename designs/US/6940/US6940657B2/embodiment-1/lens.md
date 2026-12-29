# Zoom lens, 6 elements, 28.94 to 77.3 mm, f/4.8 to 11.2

- lens: US6940657B2/embodiment-1
- source: US6940657B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.94 to 77.3
- f_number: 4.8 to 11.2
- half_field_deg: 36.51 to 15.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.94 to 77.3 mm at f/4.8 to 11.2, with a half field of 36.51 to 15.42
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 28.94 | 4.8 | 36.51 | 1.44 | 7.95 | 8.24395 |
| 2 | 47.35 | 7.4 | 24.03 | 4.84 | 3.98 | 22.135045 |
| 3 | 77.3 | 11.2 | 15.42 | 9.11 | 1.25 | 42.794339 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.904 | 1 | 1.72825 / 28.46 | element 1 |
| 2 | -51.235 | 0.15 | air |  |
| 3 | 26.332 | 2.86 | 1.51823 / 58.9 | element 2 |
| 4 | -26.332 | d4 | air |  |
| 5 | infinity | 3 | air | stop |
| 6 | -13.6809 | 3.42 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -12.458 | 0.48 | air |  |
| 8 | -22.237 | 4.12 | 1.56883 / 56.36 | element 4 |
| 9 | -9.936 | d9 | air |  |
| 10 | -227.264 | 2.43 | 1.52542 / 55.78 | element 5, asphere |
| 11 | -99.5 | 3.17 | air | asphere |
| 12 | -12.113 | 1.5 | 1.7859 / 44.2 | element 6 |
| 13 | 556.239 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A8 | A10 |
|---|---|---|---|---|
| 6 | 5.2247 | -9.5233E-05 | 0 | 5.6534E-09 |
| 10 | 0 | -2.2097E-05 | -1.7009E-09 | 6.5248E-11 |
| 11 | 0 | -1.0958E-04 | -7.2602E-09 | 7.0427E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.94 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 47.35 | mm | 0.189 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 77.3 | mm | 0.309 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
