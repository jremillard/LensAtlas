# Zoom lens, 7 elements, 24.699 to 47.002 mm, f/3.96 to 7.6

- lens: US5353163A/embodiment-19
- source: US5353163A
- example: Embodiment 19, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.699 to 47.002
- f_number: 3.96 to 7.6
- half_field_deg: 40.45 to 24.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 7 elements and one
aspheric surface. The focal length is 24.699 to 47.002 mm at f/3.96 to 7.6, with a half field of
40.45 to 24.85 degrees. The table gives 3 positions.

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
| 1 | 24.6992 | 3.96 | 40.45 | 13.372 | 5.600933 |
| 2 | 35 | not given | not given | 7.5415 | 18.819542 |
| 3 | 47.0018 | 7.6 | 24.85 | 3.9717 | 34.219594 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.944 | 1.4 | 1.60311 / 60.7 | element 1 |
| 2 | 9.227 | 7.41 | air |  |
| 3 | 15.248 | 5 | 1.66755 / 42 | element 2 |
| 4 | -63.535 | 1.5 | air |  |
| 5 | -22.358 | 3.67 | 1.79631 / 40.9 | element 3 |
| 6 | 10.488 | 3.5 | 1.5186 / 69.9 | element 4 |
| 7 | -18.87 | 0.2 | air |  |
| 8 | 53.861 | 2.8 | 1.5186 / 69.9 | element 5 |
| 9 | -14.283 | d9 | air |  |
| 10 | -22.342 | 2.3 | 1.71736 / 29.5 | element 6, asphere |
| 11 | -17.827 | 4.95 | air |  |
| 12 | -10.139 | 1.3 | 1.7481 / 52.3 | element 7 |
| 13 | -33.026 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.784E-05 | 6.94E-07 | -4.462E-09 | 5.012E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6992 | mm | 0.0988 | printed | lens table of Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 47.0018 | mm | 0.188 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 10, A4, A6 and A10. The table prints them with a minus sign, the
  claims of the patent print them positive. With the claims the blur on the axis is about 21 times
  smaller, and over the field about 20 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
