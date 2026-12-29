# Zoom lens, 14 elements, 24.704 to 102.003 mm, f/3.6 to 5.7

- lens: US5606459A/embodiment-2
- source: US5606459A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.704 to 102.003
- f_number: 3.6 to 5.7
- half_field_deg: 42.32 to 11.81
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High magnification zoom lens". It has 14 elements
and one aspheric surface. The focal length is 24.704 to 102.003 mm at f/3.6 to 5.7, with a half
field of 42.32 to 11.81 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d17 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.7045 | 3.6 | 42.32 | 1.3779 | 1.6387 | 20.0988 | 13.3223 | 2.7102 | 37.9395 |
| 2 | 49.9997 | not given | not given | 13.8507 | 5.5477 | 7.7744 | 8.3786 | 4.1303 | 62.18338 |
| 3 | 102.0033 | 5.7 | 11.81 | 36.5549 | 3.5501 | 2.8625 | 5.4221 | 6.0872 | 75.58818 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.117 | 1.3 | 1.80458 / 25.5 | element 1 |
| 2 | 54.759 | 7 | 1.5186 / 70.1 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 57.233 | 3.8 | 1.56384 / 60.8 | element 3 |
| 5 | 130.143 | d5 | air |  |
| 6 | -785.211 | 1.3 | 1.78797 / 47.5 | element 4, asphere |
| 7 | 15.995 | 6 | air |  |
| 8 | -206.702 | 3.5 | 1.60137 / 32.3 | element 5 |
| 9 | -38.849 | d9 | air |  |
| 10 | -26.086 | 1.3 | 1.7481 / 52.3 | element 6 |
| 11 | 25.438 | 2.9 | 1.80458 / 25.5 | element 7 |
| 12 | -216.355 | d12 | air |  |
| 13 | 59.344 | 3.5 | 1.51835 / 60.3 | element 8 |
| 14 | -53.229 | 0.1 | air |  |
| 15 | 27.608 | 7 | 1.51435 / 54.6 | element 9 |
| 16 | -26.108 | 2 | 1.80384 / 33.9 | element 10 |
| 17 | 121.415 | d17 | air |  |
| 18 | 44.891 | 4.5 | 1.5168 / 64.1 | element 11 |
| 19 | -38.478 | 2.5 | air |  |
| 20 | 128.046 | 2.1 | 1.79504 / 28.6 | element 12 |
| 21 | 16.039 | 7.3 | 1.61293 / 37 | element 13 |
| 22 | -51.248 | d22 | air |  |
| 23 | -18.758 | 1.5 | 1.77279 / 49.4 | element 14 |
| 24 | -32.036 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.261E-05 | -4.342E-09 | -6.459E-11 | 1.397E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7045 | mm | 0.0988 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.9997 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.0033 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9993 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.1941 | mm | 0.241 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.4687 | mm | 0.294 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands between the third and the fourth lens group. It does not say at what distance, so
  surface 13 next to it is used.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 62.1834),
  `bf_3` (calculated 75.5882). The patent prints spaces for this position that do not give them.
