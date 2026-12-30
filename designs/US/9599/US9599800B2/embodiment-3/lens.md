# Zoom lens, 12 elements, 4.37 to 189.5 mm, f/3.5 to 6.8

- lens: US9599800B2/embodiment-3
- source: US9599800B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 189.5
- f_number: 3.5 to 6.8
- half_field_deg: 36.02 to 1.17
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 6 aspheric surfaces. The focal length is 4.37 to 189.5
mm at f/3.5 to 6.8, with a half field of 36.02 to 1.17 degrees. The table gives 3 positions.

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
| 1 | 4.37 | 3.5 | 36.02 | 0.8 | 30.38 | 7.83 | 2.87 | 3.02 | 6.59 |
| 2 | 12.05 | 4.46 | 17.82 | 15.56 | 9.66 | 6.36 | 4.32 | 4.09 | 13.27 |
| 3 | 189.5 | 6.8 | 1.17 | 59.69 | 1.4 | 0.5 | 11.17 | 18.98 | 4.66 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.915 | 1.2 | 1.834 / 37.2 | element 1 |
| 2 | 44.373 | 4.79 | 1.497 / 81.5 | element 2 |
| 3 | -154.375 | 0.05 | air |  |
| 4 | 36.68 | 3.05 | 1.48749 / 70.2 | element 3 |
| 5 | 114.337 | d5 | air |  |
| 6 | 504.493 | 0.6 | 1.83481 / 42.7 | element 4 |
| 7 | 7.748 | 4.4 | air |  |
| 8 | -20.295 | 0.5 | 1.804 / 46.6 | element 5 |
| 9 | 45.122 | 0.05 | air |  |
| 10 | 19.033 | 1.93 | 1.94595 / 18 | element 6 |
| 11 | 1544.942 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 8.624 | 2.75 | 1.4971 / 81.6 | element 7, asphere |
| 14 | -37.409 | 2.61 | air | asphere |
| 15 | 26.608 | 0.4 | 1.8061 / 33.3 | element 8 |
| 16 | 8.842 | 0.98 | air |  |
| 17 | 16.417 | 1.56 | 1.4971 / 81.6 | element 9, asphere |
| 18 | -20.552 | 1.6 | air | asphere |
| 19 | infinity | d19 | air | stop |
| 20 | -30.283 | 0.7 | 1.5316 / 55.8 | element 10, asphere |
| 21 | 26.328 | d21 | air | asphere |
| 22 | 17.46 | 2.9 | 1.5316 / 55.8 | element 11 |
| 23 | -21.988 | 0.3 | air |  |
| 24 | -25.624 | 0.7 | 2.10205 / 16.8 | element 12 |
| 25 | -33.598 | d25 | air |  |
| 26 | infinity | 1 | 1.51633 / 64.1 |  |
| 27 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.278153 | -7.82789E-05 | -3.21157E-06 | -4.64299E-08 |
| 14 | 0 | 1.06827E-04 | -5.30889E-06 | 0 |
| 17 | 0 | -3.62509E-05 | -2.23194E-06 | 0 |
| 18 | 0 | -2.85881E-05 | -4.55892E-07 | 0 |
| 20 | 6.52233 | 1.17143E-05 | 0 | 0 |
| 21 | -2.12791 | 2.80929E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.79 | mm | 0.0312 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12.05 | mm | 0.0482 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.47 | mm | 0.0579 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 189.5 | mm | 0.758 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.86 | mm | 0.0948 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
