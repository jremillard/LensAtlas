# Zoom lens, 12 elements, 4.38 to 189.5 mm, f/3.51 to 6.78

- lens: US9599800B2/embodiment-1
- source: US9599800B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 189.5
- f_number: 3.51 to 6.78
- half_field_deg: 35.94 to 1.17
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.38 to 189.5
mm at f/3.51 to 6.78, with a half field of 35.94 to 1.17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.38 | 3.51 | 35.94 | 0.8 | 30.36 | 7.85 | 2.83 | 2.95 | 6.45 |
| 2 | 12.2 | 4.57 | 17.63 | 15.56 | 9.95 | 6.1 | 4.25 | 3.85 | 13.31 |
| 3 | 189.5 | 6.78 | 1.17 | 59.69 | 1.4 | 0.5 | 11.12 | 18.84 | 4.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.913 | 1.2 | 1.834 / 37.2 | element 1 |
| 2 | 44.387 | 4.55 | 1.497 / 81.5 | element 2 |
| 3 | -154.419 | 0.05 | air |  |
| 4 | 36.675 | 3.05 | 1.48749 / 70.2 | element 3 |
| 5 | 114.342 | d5 | air |  |
| 6 | 507.557 | 0.6 | 1.83481 / 42.7 | element 4 |
| 7 | 7.749 | 4.4 | air |  |
| 8 | -20.281 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 45.045 | 0.05 | air |  |
| 10 | 19.048 | 1.93 | 1.94595 / 18 | element 6 |
| 11 | 1453.932 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 8.625 | 2.75 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -37.447 | 2.59 | air | asphere |
| 15 | 26.629 | 0.4 | 1.8061 / 33.3 | element 8 |
| 16 | 8.84 | 0.89 | air |  |
| 17 | 16.42 | 1.95 | 1.4971 / 81.6 | element 9, asphere |
| 18 | -20.553 | 1.6 | air | asphere |
| 19 | infinity | d19 | air | stop |
| 20 | -31.135 | 0.7 | 1.5316 / 55.8 | element 10, asphere |
| 21 | 27.006 | d21 | air | asphere |
| 22 | 16.864 | 2.9 | 1.5316 / 55.8 | element 11 |
| 23 | -20.985 | 0.3 | air |  |
| 24 | -25.415 | 0.7 | 1.80809 / 22.8 | element 12 |
| 25 | -46.565 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.278153 | -8.03728E-05 | -2.7681E-06 | -3.05048E-08 |
| 14 | 0 | 1.08506E-04 | -4.47173E-06 | 0 |
| 17 | 0 | -1.61675E-05 | -2.74725E-06 | 0 |
| 18 | 0 | -1.96008E-05 | -8.92431E-07 | 0 |
| 20 | -1.82035 | 2.2891E-05 | 0 | 0 |
| 21 | 4.88465 | 3.04587E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.64 | mm | 0.0306 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.51 | mm | 0.058 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 189.5 | mm | 0.758 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.81 | mm | 0.0948 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
