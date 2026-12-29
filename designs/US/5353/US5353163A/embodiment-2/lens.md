# Zoom lens, 7 elements, 24.7 to 48.5 mm, f/4.01 to 7.87

- lens: US5353163A/embodiment-2
- source: US5353163A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 4.01 to 7.87
- half_field_deg: 40.4 to 24.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 7 elements and one
aspheric surface. The focal length is 24.7 to 48.5 mm at f/4.01 to 7.87, with a half field of 40.4
to 24.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 24.7 | 4.01 | 40.4 | 14.779 | 4.308702 |
| 2 | 35 | not given | not given | 8.5239 | 16.570148 |
| 3 | 48.5003 | 7.87 | 24.25 | 4.3486 | 32.641516 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.582 | 1.4 | 1.5186 / 69.9 | element 1 |
| 2 | 14.913 | 10 | air |  |
| 3 | 12.918 | 3 | 1.67003 / 47.1 | element 2 |
| 4 | 67.006 | 1.5 | air |  |
| 5 | -21.1 | 3.3 | 1.80218 / 44.7 | element 3 |
| 6 | 9.053 | 4.7 | 1.5186 / 69.9 | element 4 |
| 7 | -22.449 | 1 | air |  |
| 8 | 28.564 | 3 | 1.5186 / 69.9 | element 5 |
| 9 | -15.476 | d9 | air |  |
| 10 | -25.423 | 2.3 | 1.79668 / 45.4 | element 6 |
| 11 | -18.559 | 5.4 | air | asphere |
| 12 | -12.104 | 1.3 | 1.77279 / 49.4 | element 7 |
| 13 | -91.224 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -1.125E-06 | -2.433E-07 | 1.205E-09 | -7.595E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.3098 | mm | 0.0172 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.5718 | mm | 0.0663 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 48.5003 | mm | 0.194 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.6435 | mm | 0.131 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
