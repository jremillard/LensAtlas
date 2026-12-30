# Zoom lens, 7 elements, 24.7 to 47 mm, f/4.08 to 7.82

- lens: US5353163A/embodiment-14
- source: US5353163A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 47
- f_number: 4.08 to 7.82
- half_field_deg: 40.65 to 24.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 7 elements and one
aspheric surface. The focal length is 24.7 to 47 mm at f/4.08 to 7.82, with a half field of 40.65 to
24.95 degrees. The table gives 3 positions.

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
| 1 | 24.7 | 4.08 | 40.65 | 13.2523 | 6.387878 |
| 2 | 35 | not given | not given | 7.3493 | 19.778785 |
| 3 | 47 | 7.82 | 24.95 | 3.7351 | 35.379788 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.435 | 1.4 | 1.6968 / 55.6 | element 1 |
| 2 | 8.392 | 3.3 | air |  |
| 3 | 11.239 | 5.4 | 1.57501 / 41.4 | element 2 |
| 4 | -29.971 | 0.7 | air |  |
| 5 | -14.229 | 3.5 | 1.79631 / 40.9 | element 3 |
| 6 | 11.077 | 3.8 | 1.5186 / 69.9 | element 4 |
| 7 | -14.555 | 0.2 | air |  |
| 8 | 47.678 | 2.8 | 1.5186 / 69.9 | element 5 |
| 9 | -13.366 | d9 | air |  |
| 10 | -27.913 | 2.6 | 1.7424 / 49.4 | element 6, asphere |
| 11 | -19.186 | 4.6 | air |  |
| 12 | -10.455 | 1.3 | 1.64 / 60 | element 7 |
| 13 | -95.825 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.439E-05 | 1.04E-07 | 1.11E-09 | 1.862E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 10, A4, A6 and A10. The table prints them with a minus sign, the
  claims of the patent print them positive. With the claims the blur on the axis is about 10 times
  smaller, and over the field about 11 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
