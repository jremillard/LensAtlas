# Zoom lens, 7 elements, 28.8 to 67.9 mm, f/3.6 to 8.49

- lens: US5353163A/embodiment-7
- source: US5353163A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 67.9
- f_number: 3.6 to 8.49
- half_field_deg: 36.3 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 7 elements and one
aspheric surface. The focal length is 28.8 to 67.9 mm at f/3.6 to 8.49, with a half field of 36.3 to
17.65 degrees. The table gives 3 positions.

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
| 1 | 28.8 | 3.6 | 36.3 | 16.2789 | 5.565843 |
| 2 | 45 | not given | not given | 8.6414 | 23.491361 |
| 3 | 67.9005 | 8.49 | 17.65 | 4.0621 | 48.832871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.849 | 1.4 | 1.6228 / 57 | element 1 |
| 2 | 13.482 | 8.2 | air |  |
| 3 | 14.827 | 3.2 | 1.67003 / 47.1 | element 2 |
| 4 | 232.513 | 2 | air |  |
| 5 | -17.188 | 3.3 | 1.80218 / 44.7 | element 3 |
| 6 | 13.072 | 4.7 | 1.5186 / 69.9 | element 4 |
| 7 | -16.673 | 0.15 | air |  |
| 8 | 44.207 | 2.7 | 1.5168 / 64.1 | element 5 |
| 9 | -17.869 | d9 | air |  |
| 10 | -38.731 | 3.1 | 1.75692 / 31.6 | element 6, asphere |
| 11 | -24.465 | 5 | air |  |
| 12 | -11.987 | 1.3 | 1.84042 / 43.3 | element 7 |
| 13 | -49.324 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 2.427E-05 | 2.213E-07 | 1.675E-10 | 4.614E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.5645 | mm | 0.0223 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.4879 | mm | 0.094 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 67.9005 | mm | 0.272 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.8245 | mm | 0.195 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
