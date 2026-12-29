# Zoom lens, 7 elements, 24.7 to 34 mm, f/4.1 to 5.65

- lens: US5353163A/embodiment-1
- source: US5353163A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 34
- f_number: 4.1 to 5.65
- half_field_deg: 40.45 to 32.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 7 elements and one
aspheric surface. The focal length is 24.7 to 34 mm at f/4.1 to 5.65, with a half field of 40.45 to
32.85 degrees. The table gives 3 positions.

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
| 1 | 24.7 | 4.1 | 40.45 | 12.9868 | 4.389644 |
| 2 | 28 | not given | not given | 9.3127 | 9.639436 |
| 3 | 34 | 5.65 | 32.85 | 4.4598 | 19.184472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.65 | 1.4 | 1.6228 / 57 | element 1 |
| 2 | 11.723 | 5 | air |  |
| 3 | 13.335 | 2.5 | 1.79631 / 40.9 | element 2 |
| 4 | 46.542 | 2 | air |  |
| 5 | -15.567 | 3.3 | 1.79631 / 40.9 | element 3 |
| 6 | 12.959 | 4 | 1.5186 / 69.9 | element 4 |
| 7 | -15.241 | 0.1 | air |  |
| 8 | 26.064 | 2 | 1.5186 / 69.9 | element 5 |
| 9 | -18.856 | d9 | air |  |
| 10 | -28.03 | 2.3 | 1.79668 / 45.4 | element 6 |
| 11 | -21.549 | 6.6 | air |  |
| 12 | -15.352 | 1.3 | 1.6968 / 55.6 | element 7, asphere |
| 13 | -123.872 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -2.81E-05 | -2.017E-08 | -1.98E-10 | -1.268E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.3908 | mm | 0.0176 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.6408 | mm | 0.0386 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 19.1862 | mm | 0.0767 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 9 next to it is used.
