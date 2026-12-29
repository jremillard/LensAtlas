# Zoom lens, 7 elements, 28.807 to 53.486 mm, f/4.5 to 5.62

- lens: US5353163A/embodiment-4
- source: US5353163A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.807 to 53.486
- f_number: 4.5 to 5.62
- half_field_deg: 36.15 to 22.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 7 elements and one
aspheric surface. The focal length is 28.807 to 53.486 mm at f/4.5 to 5.62, with a half field of
36.15 to 22.25 degrees. The table gives 3 positions.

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
| 1 | 28.8068 | 4.5 | 36.15 | 14.5448 | 8.071704 |
| 2 | 37.9904 | not given | not given | 9.1528 | 19.86785 |
| 3 | 53.4859 | 5.62 | 22.25 | 4.2528 | 39.770628 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.67 | 1.4 | 1.6228 / 57 | element 1 |
| 2 | 13.333 | 7.5 | air |  |
| 3 | 15.86 | 2.5 | 1.744 / 45 | element 2 |
| 4 | 82.002 | 2 | air |  |
| 5 | -17.913 | 3.3 | 1.80218 / 44.7 | element 3 |
| 6 | 13.483 | 4.7 | 1.5186 / 70 | element 4 |
| 7 | -16.789 | 1 | air |  |
| 8 | 29.915 | 3 | 1.5186 / 70 | element 5 |
| 9 | -19.657 | d9 | air |  |
| 10 | -22.629 | 2.3 | 1.79668 / 45.4 | element 6 |
| 11 | -16.126 | 4.4 | air | asphere |
| 12 | -12.072 | 1.3 | 1.78797 / 47.5 | element 7 |
| 13 | -64.687 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -3.536E-06 | -2.223E-08 | -1.381E-10 | -1.133E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8068 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.0716 | mm | 0.0323 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 37.9904 | mm | 0.152 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.868 | mm | 0.0795 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 53.4859 | mm | 0.214 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.772 | mm | 0.159 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
