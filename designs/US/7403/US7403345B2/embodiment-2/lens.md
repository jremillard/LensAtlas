# Zoom lens, 8 elements, 6.42 to 18.49 mm, f/1.88 to 3.43

- lens: US7403345B2/embodiment-2
- source: US7403345B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.42 to 18.49
- f_number: 1.88 to 3.43
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic imaging
apparatus using the same". It has 8 elements and 7 aspheric surfaces. The focal length is 6.42 to
18.49 mm at f/1.88 to 3.43. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.42 | 1.8778 | not given | 14.88305 | 1.89485 | 3.26126 | 0.50009 |
| 2 | 11.01025 | 2.4831 | not given | 6.9758 | 6.1955 | 2.5341 | 0.49998 |
| 3 | 18.48952 | 3.4338 | not given | 2.28964 | 11.88154 | 1.6 | 0.49965 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.3442 | 0.8 | 1.497 / 81.54 | element 1, asphere |
| 2 | 13.4553 | 0.5314 | 1.63494 / 23.22 | element 2 |
| 3 | 28.523 | d3 | air | asphere |
| 4 | infinity | 0.3 | air | stop |
| 5 | 9.0189 | 1.7947 | 1.77377 / 47.18 | element 3, asphere |
| 6 | -17.3973 | 0.0791 | air | asphere |
| 7 | 7.2281 | 1.7188 | 1.816 / 46.62 | element 4 |
| 8 | -40.0282 | 0.4 | 1.76182 / 26.52 | element 5 |
| 9 | 5.8 | 0.1 | 1.63494 / 23.22 | element 6 |
| 10 | 3.3167 | d10 | air | asphere |
| 11 | -17.7768 | 0.5 | 1.497 / 81.54 | element 7, asphere |
| 12 | 390.0428 | 2.38679 | air |  |
| 13 | 75.0584 | 1.35 | 1.83481 / 42.71 | element 8, asphere |
| 14 | -9.4 | d14 | air |  |
| 15 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -6.7681 | 0 | 1.0812E-06 | -1.3937E-08 |
| 3 | -7.1823 | 2.5037E-04 | 4.0271E-07 | -1.3487E-08 |
| 5 | -1.0055 | -2.1413E-04 | 0 | 0 |
| 6 | -43.9099 | -1.2952E-04 | 0 | 0 |
| 10 | 0 | -3.691E-03 | 8.6183E-05 | -2.7146E-05 |
| 11 | 0 | -4.8312E-04 | 1.1957E-05 | 0 |
| 13 | 0 | -3.7266E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.42 | mm | 0.0257 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 11.01025 | mm | 0.044 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 18.48952 | mm | 0.074 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
