# Zoom lens, 7 elements, 28.8 to 77.6 mm, f/4.2 to 5.8

- lens: US5563739A/embodiment-3
- source: US5563739A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.6
- f_number: 4.2 to 5.8
- half_field_deg: 38.3 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Standard zoom lens". It has 7 elements and one
aspheric surface. The focal length is 28.8 to 77.6 mm at f/4.2 to 5.8, with a half field of 38.3 to
15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.2 | 38.3 | 34.3389 | 0 | 49.4333 |
| 2 | 50 | not given | not given | 11.8219 | 10 | 59.6988 |
| 3 | 77.6 | 5.8 | 15.6 | 0.9423 | 15 | 81.0821 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.15 | 1.7 | 1.80411 / 46.5 | element 1 |
| 2 | 25.427 | 4 | air | asphere |
| 3 | 69.09 | 1.7 | 1.86994 / 39.8 | element 2 |
| 4 | 21.532 | 5.88 | air |  |
| 5 | 29.439 | 3.7 | 1.80458 / 25.5 | element 3 |
| 6 | 79.654 | d6 | air |  |
| 7 | 102.179 | 2.5 | 1.51454 / 54.6 | element 4 |
| 8 | -92.066 | 0.1 | air |  |
| 9 | 21.269 | 4 | 1.6516 / 58.5 | element 5 |
| 10 | 203.932 | 5.7 | air |  |
| 11 | -42.892 | 5 | 1.80458 / 25.5 | element 6 |
| 12 | 21.795 | 1 | air |  |
| 13 | 45.486 | 4 | 1.62588 / 35.7 | element 7 |
| 14 | -24.299 | d14 | air |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.427 | -1.2737E-06 | -4.4756E-09 | -6.8479E-12 | -1.3969E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the lens components L4 and L5 of the second lens unit. It does not
  say at what distance, so surface 11 next to it is used.
