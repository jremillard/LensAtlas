# Zoom lens, 8 elements, 28.799 to 77.599 mm, f/3.45 to 5.8

- lens: US5563739A/embodiment-4
- source: US5563739A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.799 to 77.599
- f_number: 3.45 to 5.8
- half_field_deg: 38.3 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Standard zoom lens". It has 8 elements and one
aspheric surface. The focal length is 28.799 to 77.599 mm at f/3.45 to 5.8, with a half field of
38.3 to 15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 |
|---|---|---|---|---|---|---|
| 1 | 28.7985 | 3.45 | 38.3 | 39.3926 | 0 | 40.9879 |
| 2 | 50 | not given | not given | 13.3639 | 6 | 51.9548 |
| 3 | 77.5987 | 5.8 | 15.4 | 0.7884 | 12 | 68.0428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.057 | 1.8 | 1.79631 / 40.9 | element 1 |
| 2 | 34 | 0.03 | 1.49521 / 56.3 | element 2 |
| 3 | 28.314 | 4.5 | air | asphere |
| 4 | 72.273 | 1.8 | 1.79668 / 45.4 | element 3 |
| 5 | 23.479 | 4.3 | air |  |
| 6 | 31.356 | 5.1 | 1.79504 / 28.6 | element 4 |
| 7 | 161.301 | d7 | air |  |
| 8 | 29.445 | 3.5 | 1.5168 / 64.1 | element 5 |
| 9 | -309.15 | 0.1 | air |  |
| 10 | 19.79 | 4 | 1.48749 / 70.4 | element 6 |
| 11 | -432.278 | 4.3 | air |  |
| 12 | -54.895 | 6.85 | 1.79504 / 28.6 | element 7 |
| 13 | 16.97 | 1.3 | air |  |
| 14 | 35.019 | 3 | 1.62588 / 35.7 | element 8 |
| 15 | -38.331 | d15 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.4 | -6.0429E-06 | 3.5851E-10 | -3.4196E-11 | 2.683E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7985 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 77.5987 | mm | 0.31 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the lens components L4 and L5 of the second lens unit. It does not
  say at what distance, so surface 12 next to it is used.
