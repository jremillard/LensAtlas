# Zoom lens, 12 elements, 5.13 to 68.25 mm, f/3.02 to 5.93

- lens: US9939634B2/embodiment-1
- source: US9939634B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 68.25
- f_number: 3.02 to 5.93
- half_field_deg: 33.03 to 3.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 3 aspheric surfaces. The focal length is 5.13 to 68.25 mm at
f/3.02 to 5.93, with a half field of 33.03 to 3.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.02 | 33.03 | 0.94 | 15.81 | 1.9 | 2.5 | 6.53 |
| 2 | 19.59 | 4.73 | 11.19 | 10.25 | 3.51 | 2.78 | 1.09 | 16.85 |
| 3 | 68.25 | 5.93 | 3.25 | 22.87 | 0.71 | 2.98 | 20.42 | 6.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.542 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 28.475 | 2.74 | 1.497 / 81.5 | element 2 |
| 3 | 2493.581 | 0.2 | air |  |
| 4 | 26.865 | 2.17 | 1.6968 / 55.5 | element 3 |
| 5 | 136.341 | d5 | air |  |
| 6 | 2436.982 | 1.03 | 1.85135 / 40.1 | element 4 |
| 7 | 5.904 | 2.56 | air | asphere |
| 8 | -12.706 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 37.693 | 0.2 | air |  |
| 10 | 14.605 | 1.37 | 1.94595 / 18 | element 6 |
| 11 | -215.216 | d11 | air |  |
| 12 | 7.944 | 1.38 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -59.91 | 0.86 | air | asphere |
| 14 | infinity | 1.39 | air | stop |
| 15 | 10.467 | 0.6 | 1.94595 / 18 | element 8 |
| 16 | 6.384 | 0.53 | air |  |
| 17 | 19.59 | 1.37 | 1.60311 / 60.6 | element 9 |
| 18 | -18.355 | d18 | air |  |
| 19 | 452.291 | 0.5 | 1.48749 / 70.2 | element 10 |
| 20 | 31.753 | d20 | air |  |
| 21 | 16.612 | 1.44 | 1.6968 / 55.5 | element 11 |
| 22 | 153.432 | 0.6 | 1.72825 / 28.5 | element 12 |
| 23 | 51.937 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -2.35333 | 1.49919E-03 | -2.81439E-06 | 3.23263E-07 | 1.76871E-08 |
| 12 | 1.29966 | -1.03059E-03 | -8.43554E-05 | 5.54525E-06 | -7.59601E-07 |
| 13 | 212.676 | -3.61241E-04 | -6.62061E-05 | 4.12821E-06 | -5.75474E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.94 | mm | 0.0318 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 19.59 | mm | 0.0784 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 18.26 | mm | 0.073 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68.25 | mm | 0.273 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 8.34 | mm | 0.0341 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
