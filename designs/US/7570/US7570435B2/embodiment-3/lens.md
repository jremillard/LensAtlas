# Zoom lens, 7 elements, 5.57 to 16.7 mm, f/2.94 to 5.56

- lens: US7570435B2/embodiment-3
- source: US7570435B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.57 to 16.7
- f_number: 2.94 to 5.56
- half_field_deg: 33.97 to 11.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 7 elements and 4 aspheric surfaces. The focal length is 5.57 to 16.7 mm at f/2.94 to 5.56,
with a half field of 33.97 to 11.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.57 | 2.94 | 33.97 | 14.38 | 2.7 | 6.45 |
| 2 | 8.82 | 3.77 | 21.97 | 8.04 | 9.14 | 4.83 |
| 3 | 16.7 | 5.56 | 11.855 | 2.03 | 19.4 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -84.423 | 1.1 | 1.514 / 63.3 | element 1 |
| 2 | 5.404 | 2.309 | air | asphere |
| 3 | 14.387 | 1.6 | 1.9 / 24 | element 2 |
| 4 | 26.719 | d4 | air | stop, asphere |
| 5 | infinity | 0.3 | air |  |
| 6 | 4.964 | 1.9 | 1.805 / 41 | element 3, asphere |
| 7 | 144.593 | 0.5 | 1.717 / 29.5 | element 4 |
| 8 | 4.496 | 0.6 | air |  |
| 9 | 43.557 | 0.6 | 1.62 / 36.3 | element 5 |
| 10 | 6.034 | 1.2 | 1.589 / 61.3 | element 6 |
| 11 | -10.835 | d11 | air |  |
| 12 | -237.873 | 1.1 | 1.665 / 55.2 | element 7 |
| 13 | -14.202 | d13 | air | asphere |
| 14 | infinity | 0.9 | 1.517 / 64.2 |  |
| 15 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.6222 | 2.697E-04 | -9.608E-06 | -1.996E-07 | 4.805E-09 | 0 |
| 4 | 0 | -2.732E-04 | 9.958E-06 | -1.37E-07 | 0 | 0 |
| 6 | 0 | -5.198E-04 | -1.81E-05 | 1.721E-06 | -1.33E-07 | 0 |
| 13 | 0 | 4.072E-04 | -5.13E-05 | 6.943E-06 | -4.141E-07 | 9.128E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.57 | mm | 0.0223 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.82 | mm | 0.0353 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 16.7 | mm | 0.0668 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
