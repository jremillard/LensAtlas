# Zoom lens, 10 elements, 1 to 2.366 mm, f/3.61 to 5.66

- lens: US5793536A/embodiment-3
- source: US5793536A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.366
- f_number: 3.61 to 5.66
- half_field_deg: 47.75 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 10 elements and one aspheric
surface. The focal length is 1 to 2.366 mm at f/3.61 to 5.66, with a half field of 47.75 to 24
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d18 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.61 | 47.75 | 1.70279 | -0.00945 | 1.97795 |
| 2 | 1.70744 | not given | not given | 0.52436 | 0.28182 | 2.51888 |
| 3 | 2.36602 | 5.66 | 24 | 0.06061 | 0.55307 | 3.02242 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3998 | 0.1037 | 1.80218 / 44.69 | element 1 |
| 2 | 1.2196 | 0.0018 | 1.50625 / 55.63 | element 2 |
| 3 | 0.9551 | 0.7632 | air | asphere |
| 4 | -139.4779 | 0.0976 | 1.796681 / 45.37 | element 3 |
| 5 | 1.3282 | 0.26 | air |  |
| 6 | 1.8337 | 0.2744 | 1.7552 / 27.61 | element 4 |
| 7 | -153.7854 | d7 | air |  |
| 8 | 3.9286 | 0.1403 | 1.5168 / 64.1 | element 5 |
| 9 | -5.683 | 0.0061 | air |  |
| 10 | 1.0989 | 0.1646 | 1.51823 / 58.9 | element 6 |
| 11 | 3.8558 | 0.122 | air |  |
| 12 | infinity | 0.0305 | air | stop |
| 13 | 1.2621 | 0.3997 | 1.51823 / 58.9 | element 7 |
| 14 | -1.3576 | 0.122 | 1.834 / 37.17 | element 8 |
| 15 | 0.9562 | 0.061 | air |  |
| 16 | 2.0528 | 0.061 | 1.834 / 37.17 | element 9 |
| 17 | 0.9714 | 0.3049 | 1.5168 / 64.1 | element 10 |
| 18 | -1.1079 | d18 | air |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | -0.8043 | 1.6357E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.70744 | mm | 0.00683 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 2.36602 | mm | 0.00946 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
