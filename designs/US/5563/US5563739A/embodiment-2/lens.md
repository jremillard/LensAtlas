# Zoom lens, 8 elements, 28.8 to 77.6 mm, f/4.1 to 5.9

- lens: US5563739A/embodiment-2
- source: US5563739A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 77.6
- f_number: 4.1 to 5.9
- half_field_deg: 38.35 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Standard zoom lens". It has 8 elements and one
aspheric surface. The focal length is 28.8 to 77.6 mm at f/4.1 to 5.9, with a half field of 38.35 to
15.55 degrees. The table gives 3 positions.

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
| 1 | 28.8 | 4.1 | 38.35 | 35.8715 | -0.0802 | 47.8966 |
| 2 | 50 | not given | not given | 12.2288 | 9.9199 | 57.1971 |
| 3 | 77.6 | 5.9 | 15.55 | 0.8053 | 14.9199 | 77.3241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.116 | 1.7 | 1.84042 / 43.4 | element 1 |
| 2 | 25.269 | 6 | air |  |
| 3 | 103.853 | 0.03 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 73 | 1.7 | 1.84042 / 43.4 | element 3 |
| 5 | 23.539 | 6.35 | air |  |
| 6 | 30.899 | 4 | 1.7847 / 26.1 | element 4 |
| 7 | 75.6 | d7 | air |  |
| 8 | 65.073 | 2.5 | 1.56883 / 56.1 | element 5 |
| 9 | -154.543 | 0.1 | air |  |
| 10 | 21.001 | 3.5 | 1.6516 / 58.5 | element 6 |
| 11 | 103.536 | 5.7 | air |  |
| 12 | -67.48 | 5 | 1.80458 / 25.5 | element 7 |
| 13 | 19.775 | 1 | air |  |
| 14 | 38.998 | 3.5 | 1.62588 / 35.7 | element 8 |
| 15 | -29.855 | d15 | air |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -10.3 | 6.3775E-06 | 4.0743E-10 | 1.2946E-11 | -2.5797E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the lens components L4 and L5 of the second lens unit. It does not
  say at what distance, so surface 12 next to it is used.
