# Zoom lens, 8 elements, 24.7 to 47 mm, f/4 to 7.61

- lens: US5353163A/embodiment-12
- source: US5353163A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 47
- f_number: 4 to 7.61
- half_field_deg: 40.45 to 25.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements and one
aspheric surface. The focal length is 24.7 to 47 mm at f/4 to 7.61, with a half field of 40.45 to
25.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d15 |
|---|---|---|---|---|---|
| 1 | 24.7 | 4 | 40.45 | 13.6683 | 5.942482 |
| 2 | 35 | not given | not given | 8.0201 | 18.321721 |
| 3 | 47 | 7.61 | 25.05 | 4.5619 | 32.741217 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 646.314 | 1.4 | 1.5186 / 70.1 | element 1 |
| 2 | 14.895 | 5.94 | air |  |
| 3 | 56.368 | 2 | 1.56384 / 60.8 | element 2 |
| 4 | -394.173 | 0.45 | air |  |
| 5 | 12.463 | 3 | 1.60717 / 40.4 | element 3 |
| 6 | 143.065 | 1.5 | air |  |
| 7 | -20.295 | 3.3 | 1.79631 / 40.9 | element 4 |
| 8 | 9.059 | 4.58 | 1.5186 / 70.1 | element 5 |
| 9 | -22.896 | 0.2 | air |  |
| 10 | 28.452 | 2.81 | 1.5186 / 70.1 | element 6 |
| 11 | -15.372 | d11 | air |  |
| 12 | -28.348 | 2.3 | 1.80384 / 33.9 | element 7 |
| 13 | -17.74 | 4.17 | air | asphere |
| 14 | -10.896 | 1.3 | 1.77279 / 49.4 | element 8 |
| 15 | -102.351 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.752E-05 | -1.528E-07 | 1.863E-09 | -2.984E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.9493 | mm | 0.0238 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.3353 | mm | 0.0733 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 47 | mm | 0.188 | printed | lens table of Embodiment 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.7656 | mm | 0.131 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it at the image side in the first lens group. It does not say at what
  distance, so surface 11 next to it is used.
