# Zoom lens, 21 elements, 8.75 to 127 mm, f/1.72 to 2.25

- lens: US5579172A/embodiment-7
- source: US5579172A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.72 to 2.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 21 elements and one
aspheric surface. The focal length is 8.75 to 127 mm at f/1.72 to 2.25. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d39 |
|---|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | not given | 0.6978 | 39.2759 | 7.5525 | 1.328991 |
| 2 | 40 | not given | not given | 30.2975 | 5.5981 | 11.6305 | 1.32562 |
| 3 | 127 | 2.25 | not given | 39.7454 | 3.7092 | 4.0715 | 1.198106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 259.23 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 75.039 | 4.14 | air |  |
| 3 | 104.757 | 9.8 | 1.43875 / 95 | element 2 |
| 4 | -226.292 | 7.14 | air |  |
| 5 | 69.155 | 9.6 | 1.59319 / 67.9 | element 3 |
| 6 | -1405.961 | 0.1 | air |  |
| 7 | 49.204 | 7.2 | 1.59319 / 67.9 | element 4 |
| 8 | 146.85 | d8 | air |  |
| 9 | 219.85 | 0.9 | 1.90265 / 35.8 | element 5 |
| 10 | 12.126 | 5.15 | air |  |
| 11 | -37.16 | 2.3 | 1.86074 / 23 | element 6 |
| 12 | -20.023 | 1.05 | 1.7481 / 52.3 | element 7 |
| 13 | 34.027 | 0.1 | air | asphere |
| 14 | 27.063 | 6.5 | 1.6175 / 30.8 | element 8 |
| 15 | -12.377 | 1 | 1.84042 / 43.3 | element 9 |
| 16 | -35.592 | d16 | air |  |
| 17 | -25.915 | 0.9 | 1.80411 / 46.4 | element 10 |
| 18 | 46.251 | 2.45 | 1.86074 / 23 | element 11 |
| 19 | -218.446 | d19 | air |  |
| 20 | -64.851 | 2.65 | 1.4645 / 65.8 | element 12 |
| 21 | -30.855 | 0.1 | air |  |
| 22 | 63.447 | 3.85 | 1.4645 / 65.8 | element 13 |
| 23 | -121.631 | 0.1 | air |  |
| 24 | 55.649 | 7.55 | 1.4645 / 65.8 | element 14 |
| 25 | -35.301 | 1.7 | 1.84042 / 43.3 | element 15 |
| 26 | -81.021 | 35.65 | air |  |
| 27 | 36.304 | 6.4 | 1.4645 / 65.8 | element 16 |
| 28 | -55.538 | 0.7 | air |  |
| 29 | -78.12 | 1.5 | 1.86994 / 39.8 | element 17 |
| 30 | 27.413 | 7.2 | 1.4645 / 65.8 | element 18 |
| 31 | -52.585 | 0.1 | air |  |
| 32 | 204.963 | 5.3 | 1.51454 / 54.6 | element 19 |
| 33 | -27.126 | 1.5 | 1.86994 / 39.8 | element 20 |
| 34 | -81.659 | 0.1 | air |  |
| 35 | 29.462 | 4.6 | 1.4645 / 65.8 | element 21 |
| 36 | -957.332 | 10 | air |  |
| 37 | infinity | 30 | 1.60342 / 38.1 |  |
| 38 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.7319E-05 | -1.3187E-08 | -6.3498E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.32 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.32 | mm | 0.02 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.32 | mm | 0.0635 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.32899),
  `bf_3` (calculated 1.19811). The last space of the table is the distance to the image.
