# Zoom lens, 7 elements, 24.7 to 47 mm, f/4.08 to 7.82

- lens: US5353163A/embodiment-18
- source: US5353163A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 47
- f_number: 4.08 to 7.82
- half_field_deg: 40.6 to 24.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 7 elements and one
aspheric surface. The focal length is 24.7 to 47 mm at f/4.08 to 7.82, with a half field of 40.6 to
24.85 degrees. The table gives 3 positions.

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
| 1 | 24.7 | 4.08 | 40.6 | 13.1481 | 5.668492 |
| 2 | 35 | not given | not given | 7.3266 | 18.93645 |
| 3 | 47 | 7.82 | 24.85 | 3.7623 | 34.32323 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.841 | 1.4 | 1.62041 / 60.1 | element 1 |
| 2 | 7.751 | 3.3 | air |  |
| 3 | 14.418 | 6.5 | 1.60717 / 40.3 | element 2 |
| 4 | -23.618 | 0.7 | air |  |
| 5 | -15.309 | 3.5 | 1.80454 / 39.6 | element 3 |
| 6 | 12.359 | 3.5 | 1.5186 / 69.9 | element 4 |
| 7 | -14.332 | 0.2 | air |  |
| 8 | 188.925 | 2.8 | 1.5186 / 69.9 | element 5 |
| 9 | -11.898 | d9 | air |  |
| 10 | -27.4 | 2.6 | 1.7495 / 35.2 | element 6, asphere |
| 11 | -22.795 | 5.8 | air |  |
| 12 | -10.233 | 1.3 | 1.64 / 60 | element 7 |
| 13 | -41.493 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 3.906E-05 | 4.141E-07 | -1.854E-09 | 3.529E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 18 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 18 in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | lens table of Embodiment 18 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.6707 | mm | 0.0227 | printed | lens table of Embodiment 18 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.9887 | mm | 0.076 | printed | lens table of Embodiment 18 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.5049 | mm | 0.138 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 10, A4, A6 and A10. The table prints them with a minus sign, the
  claims of the patent print them positive. With the claims the blur on the axis is about 12 times
  smaller, and over the field about 16 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group; it moves with that group It does
  not say at what distance, so surface 9 next to it is used.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 46.7472),
  `bf_3` (calculated 34.3232). The patent prints spaces for this position that do not give them.
