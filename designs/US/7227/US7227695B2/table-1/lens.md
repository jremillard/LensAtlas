# Zoom lens, 6 elements, 4.40 to 13.00 mm, f/3.6 to 6.3

- lens: US7227695B2/table-1
- source: US7227695B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.40 to 13.00
- f_number: 3.6 to 6.3
- half_field_deg: 35.4 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 6 elements and 6
aspheric surfaces. The focal length is 4.40 to 13.00 mm at f/3.6 to 6.3, with a half field of 35.4
to 12.4 degrees. The table gives 3 positions.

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
| 1 | 4.40 | 3.6 | 35.4 | 8.6 | 3.25 | 1.17053 |
| 2 | 7.60 | 4.6 | 20.7 | 3.34 | 5.57 | 1.173237 |
| 3 | 13.00 | 6.3 | 12.4 | 0.34 | 9.48 | 1.175007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 371.737 | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 4.285 | 0.93 | air |  |
| 3 | 7.896 | 1 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 36.355 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.577 | 1.17 | 1.87408 / 41.3 | element 3, asphere |
| 7 | 250 | 1 | 1.69287 / 29.8 | element 4 |
| 8 | 1.899 | 1.55 | 1.58636 / 60.9 | element 5 |
| 9 | 6.428 | d9 | air | asphere |
| 10 | -6.904 | 0.9 | 1.65128 / 38.3 | element 6, asphere |
| 11 | -4.562 | 1 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -0.00037957 | 7.287e-05 | -5.9022e-06 |
| 4 | 0 | -0.0011275 | 5.576e-05 | -8.8593e-06 |
| 6 | 0 | -0.00025165 | -6.8257e-05 |  |
| 9 | 0 | 0.010802 | 0.0015863 | 2e-05 |
| 10 | 0 | -0.0053057 | 0.00073506 | 4.4593e-06 |
| 11 | 0 | -0.0028029 | 0.0003843 | 2.5e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.40 | mm | 0.0176 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 7.60 | mm | 0.0304 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 13.00 | mm | 0.052 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.5 | mm | 0.01 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.5 | mm | 0.01 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.5 | mm | 0.01 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.2 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.
