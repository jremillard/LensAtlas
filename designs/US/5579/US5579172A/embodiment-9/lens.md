# Zoom lens, 21 elements, 8.75 to 127 mm, f/1.72 to 2.13

- lens: US5579172A/embodiment-9
- source: US5579172A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.72 to 2.13
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 21 elements and 2
aspheric surfaces. The focal length is 8.75 to 127 mm at f/1.72 to 2.13. The table gives 3
positions.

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
| 1 | 8.75 | 1.72 | not given | 0.8543 | 47.8103 | 5.026 | 2.020612 |
| 2 | 40 | not given | not given | 34.4666 | 9.2889 | 9.9351 | 2.023225 |
| 3 | 127 | 2.13 | not given | 45.6605 | 3.7487 | 4.2814 | 2.018348 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -453.573 | 1.9 | 1.84666 / 23.8 | element 1 |
| 2 | 169.447 | 2.82 | air | asphere |
| 3 | 174.47 | 9.4 | 1.43875 / 95 | element 2 |
| 4 | -150.519 | 6.94 | air |  |
| 5 | 94.922 | 8.7 | 1.49782 / 82.6 | element 3 |
| 6 | -441.788 | 0.1 | air |  |
| 7 | 58.543 | 7.4 | 1.7481 / 52.3 | element 4 |
| 8 | 195.841 | d8 | air |  |
| 9 | 60.562 | 0.9 | 1.90265 / 35.8 | element 5 |
| 10 | 11.692 | 5.5 | air |  |
| 11 | -55.558 | 0.9 | 1.7481 / 52.3 | element 6, asphere |
| 12 | 42.524 | 0.1 | air |  |
| 13 | 20.282 | 6.2 | 1.6175 / 30.8 | element 7 |
| 14 | -17.643 | 0.9 | 1.80411 / 46.4 | element 8 |
| 15 | 41.633 | 2.4 | 1.86074 / 23 | element 9 |
| 16 | 6504.092 | d16 | air |  |
| 17 | -24.915 | 0.9 | 1.7481 / 52.3 | element 10 |
| 18 | 54.346 | 2.7 | 1.86074 / 23 | element 11 |
| 19 | -400.129 | d19 | air |  |
| 20 | -68.073 | 3.6 | 1.4645 / 65.8 | element 12 |
| 21 | -27.589 | 0.1 | air |  |
| 22 | 52.986 | 5.4 | 1.48749 / 70.2 | element 13 |
| 23 | -88.727 | 0.1 | air |  |
| 24 | 65.278 | 7.1 | 1.50137 / 56.5 | element 14 |
| 25 | -39.536 | 1.2 | 1.86994 / 39.8 | element 15 |
| 26 | -175.382 | 36.3 | air |  |
| 27 | 45.758 | 6 | 1.4645 / 65.8 | element 16 |
| 28 | -56.878 | 0.7 | air |  |
| 29 | -71.071 | 1 | 1.86994 / 39.8 | element 17 |
| 30 | 32.743 | 7.3 | 1.48749 / 70.2 | element 18 |
| 31 | -42.526 | 0.1 | air |  |
| 32 | 157.576 | 5.4 | 1.53172 / 49.1 | element 19 |
| 33 | -29.546 | 1 | 1.86994 / 39.8 | element 20 |
| 34 | -130.985 | 0.1 | air |  |
| 35 | 29.193 | 4.4 | 1.48749 / 70.2 | element 21 |
| 36 | 396.494 | 10 | air |  |
| 37 | infinity | 30 | 1.60342 / 38.1 |  |
| 38 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.6949E-07 | -7.4565E-12 | 8.9183E-15 |
| 11 | 0 | 8.0949E-06 | -4.4929E-08 | 4.6469E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.02 | mm | 0.00808 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.02 | mm | 0.02 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.02 | mm | 0.0635 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Added after a second look at the text: the aspheric terms that the first reading had lost (surface
  2: A6, A8).
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
