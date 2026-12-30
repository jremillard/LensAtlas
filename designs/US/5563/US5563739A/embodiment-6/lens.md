# Zoom lens, 8 elements, 28.8 to 77.6 mm, f/3.6 to 5.8

- lens: US5563739A/embodiment-6
- source: US5563739A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.6
- f_number: 3.6 to 5.8
- half_field_deg: 38.35 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Standard zoom lens". It has 8 elements and one
aspheric surface. The focal length is 28.8 to 77.6 mm at f/3.6 to 5.8, with a half field of 38.35 to
15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d16 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38.35 | 39.3853 | 0 | 42.6827 |
| 2 | 50 | not given | not given | 13.3594 | 7 | 52.6485 |
| 3 | 77.6 | 5.8 | 15.5 | 0.7843 | 14 | 67.7359 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.29 | 1.7 | 1.88067 / 41 | element 1 |
| 2 | 22.085 | 6.7 | air |  |
| 3 | 148.413 | 0.03 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 82 | 1.7 | 1.88067 / 41 | element 3 |
| 5 | 35.649 | 2.04 | air |  |
| 6 | 33.494 | 5.3 | 1.79504 / 28.4 | element 4 |
| 7 | 427.378 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 24.453 | 3.9 | 1.48749 / 70.5 | element 5 |
| 10 | -484.479 | 0.1 | air |  |
| 11 | 19.112 | 3 | 1.62014 / 63.5 | element 6 |
| 12 | 59.638 | 4.5 | air |  |
| 13 | -166.912 | 3.45 | 1.79504 / 28.4 | element 7 |
| 14 | 14.959 | 1.2 | air |  |
| 15 | 32.079 | 4 | 1.66446 / 35.8 | element 8 |
| 16 | -57.122 | d16 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -3.1713 | 5.3206E-06 | 6.922E-09 | -9.3251E-12 | 8.571E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
