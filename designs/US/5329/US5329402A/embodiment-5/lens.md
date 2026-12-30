# Zoom lens, 9 elements, 24.7 to 48.5 mm, f/3.6 to 4.6

- lens: US5329402A/embodiment-5
- source: US5329402A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 3.6 to 4.6
- half_field_deg: 42.3 to 24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 9 elements and one
aspheric surface. The focal length is 24.7 to 48.5 mm at f/3.6 to 4.6, with a half field of 42.3 to
24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | 42.3 | 21.3221 | 39.126367 |
| 2 | 35 | not given | not given | 9.1347 | 49.411973 |
| 3 | 48.5 | 4.6 | 24 | 0.9996 | 62.891414 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.528 | 1.8 | 1.6516 / 58.5 | element 1 |
| 2 | 18.013 | 6 | air |  |
| 3 | 53.48 | 1.8 | 1.789 / 42.8 | element 2, asphere |
| 4 | 21.021 | 8.63 | air |  |
| 5 | 28.412 | 2.95 | 1.73038 / 25.5 | element 3 |
| 6 | 50.2 | d6 | air |  |
| 7 | 22.967 | 4 | 1.66755 / 42 | element 4 |
| 8 | -98.311 | 2.8 | air |  |
| 9 | 18.686 | 3 | 1.51835 / 60.2 | element 5 |
| 10 | 97.91 | 1.1 | air |  |
| 11 | -45.477 | 4 | 1.86074 / 23 | element 6 |
| 12 | 21.162 | 1.05 | air |  |
| 13 | 125.41 | 1.2 | 1.80384 / 33.9 | element 7 |
| 14 | 14.2 | 4.75 | 1.62588 / 35.7 | element 8 |
| 15 | -33.246 | 0.1 | air |  |
| 16 | -107.722 | 2 | 1.62588 / 35.7 | element 9 |
| 17 | -31.922 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.3798E-06 | -8.8883E-09 | 1.3278E-10 | -2.2943E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The Abbe number of element 5 is damaged in the text, "6 .2". Another embodiment has the same glass
  with 60.2.
- Stop: the stop S of the table, 0.0094 in front of surface 17 at position 1 and up to 7.49 behind
  it at position 3, is a diaphragm of fixed size against stray light. The table does not say where
  the aperture stop is.
