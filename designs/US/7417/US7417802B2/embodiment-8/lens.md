# Zoom lens, 19 elements, 1 to 4.7 mm, f/1.66 to 2.06

- lens: US7417802B2/embodiment-8
- source: US7417802B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 4.7
- f_number: 1.66 to 2.06
- half_field_deg: 41.15 to 10.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 19 elements and 2 aspheric surfaces. The focal length is 1 to 4.7 mm at f/1.66 to
2.06, with a half field of 41.15 to 10.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d13 | d21 | d28 | d33 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 41.15 | 0.29 | 11.29 | 0.75 | 0.78 | 0.293324 |
| 2 | 3.35 | not given | not given | 7.69 | 3.9 | 0.25 | 1.28 | 0.292201 |
| 3 | 4.7 | 2.06 | 10.55 | 9.09 | 2.49 | 0.29 | 1.24 | 0.291285 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.213 | 0.93 | 1.712995 / 53.9 | element 1 |
| 2 | 11.631 | 4.58 | air |  |
| 3 | -38.83 | 0.84 | 1.719995 / 50.2 | element 2 |
| 4 | 24.269 | 2.11 | air |  |
| 5 | -34222.16 | 2.33 | 1.84666 / 23.9 | element 3 |
| 6 | -19.876 | 5.64 | air |  |
| 7 | 22.37 | 2.8 | 1.563839 / 60.7 | element 4 |
| 8 | -22.37 | 0.39 | air |  |
| 9 | 26.314 | 0.58 | 1.84666 / 23.9 | element 5 |
| 10 | 8.291 | 2.37 | 1.518229 / 58.9 | element 6 |
| 11 | 43.63 | 0.06 | air |  |
| 12 | 9.495 | 1.6 | 1.517417 / 52.4 | element 7 |
| 13 | 54.537 | d13 | air |  |
| 14 | 7.817 | 0.29 | 1.882997 / 40.8 | element 8 |
| 15 | 2.724 | 1.23 | air |  |
| 16 | -12.708 | 1.19 | 1.808095 / 22.8 | element 9 |
| 17 | -4.264 | 0.5 | 1.8596 / 40.4 | element 10 |
| 18 | 7.038 | 0.47 | air | asphere |
| 19 | 5.999 | 1.14 | 1.60342 / 38 | element 11 |
| 20 | -5.999 | 0.2 | 1.882997 / 40.8 | element 12 |
| 21 | -10.274 | d21 | air |  |
| 22 | infinity | 1.02 | air | stop |
| 23 | -6.566 | 0.23 | 1.638539 / 55.4 | element 13 |
| 24 | 9.486 | 1.14 | 1.688931 / 31.1 | element 14 |
| 25 | -17.487 | 2.22 | air | asphere |
| 26 | 158.312 | 1.6 | 1.548141 / 45.8 | element 15 |
| 27 | -4.6 | 0.29 | 2.0033 / 28.3 | element 16 |
| 28 | -6.538 | d28 | air |  |
| 29 | 46.927 | 0.82 | 1.638539 / 55.4 | element 17 |
| 30 | -11.673 | 0.06 | air |  |
| 31 | 8.348 | 0.29 | 1.92286 / 18.9 | element 18 |
| 32 | 5.556 | 1.49 | 1.43387 / 95.1 | element 19 |
| 33 | -17.557 | d33 | air |  |
| 34 | infinity | 0.84 | 1.48749 / 70.2 |  |
| 35 | infinity | 0.26 | 1.647689 / 33.8 |  |
| 36 | infinity | 1.75 | air |  |
| 37 | infinity | 5.83 | 1.58913 / 61.2 |  |
| 38 | infinity | 1.09 | 1.51633 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 18 | 0.0636477 | -5.39706E-04 | 5.8656E-05 | 0 |
| 25 | -46.7145 | 1.13187E-04 | 8.62692E-05 | -4.62136E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 3.35 | mm | 0.0134 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 4.7 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
