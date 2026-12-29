# Zoom lens, 9 elements, 24.7 to 48.5 mm, f/3.6 to 4.6

- lens: US5329402A/embodiment-1
- source: US5329402A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 3.6 to 4.6
- half_field_deg: 42.25 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 9 elements and one
aspheric surface. The focal length is 24.7 to 48.5 mm at f/3.6 to 4.6, with a half field of 42.25 to
24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d16 | d17 |
|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | 42.25 | 21.4418 | 0.0661 | 39.5235 |
| 2 | 35 | not given | not given | 9.2069 | 5.223 | 44.319 |
| 3 | 48.5 | 4.6 | 24 | 1.0401 | 9.223 | 53.3635 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.18 | 1.8 | 1.64 / 60 | element 1 |
| 2 | 20.75 | 0.05 | 1.49712 / 55.9 | element 2 |
| 3 | 17.844 | 5 | air | asphere |
| 4 | 46.626 | 1.8 | 1.713 / 53.9 | element 3 |
| 5 | 19.042 | 7.3 | air |  |
| 6 | 25.03 | 2.8 | 1.80458 / 25.5 | element 4 |
| 7 | 40.504 | d7 | air |  |
| 8 | 31.677 | 2.6 | 1.66755 / 42 | element 5 |
| 9 | -310.911 | 4.55 | air |  |
| 10 | 21.893 | 4.3 | 1.6968 / 55.6 | element 6 |
| 11 | -96.965 | 0.4 | air |  |
| 12 | -43.791 | 5.45 | 1.86074 / 23 | element 7 |
| 13 | 20.581 | 0.9 | air |  |
| 14 | 56.236 | 1 | 1.84042 / 43.3 | element 8 |
| 15 | 17.272 | 5.35 | 1.59507 / 35.5 | element 9 |
| 16 | -21.414 | d16 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.1417 | -8.0152E-06 | -4.9345E-08 | 8.9054E-11 | -5.5232E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Surface 17 is the fixed diameter stop behind the second lens group, which only takes away marginal
  rays. The aperture stop is drawn, but its place is not told.
