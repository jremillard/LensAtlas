# Zoom lens, 15 elements, 24.7 to 107 mm, f/3.6 to 5.7

- lens: US5606459A/embodiment-3
- source: US5606459A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 107
- f_number: 3.6 to 5.7
- half_field_deg: 42.04 to 11.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High magnification zoom lens". It has 15 elements
and one aspheric surface. The focal length is 24.7 to 107 mm at f/3.6 to 5.7, with a half field of
42.04 to 11.41 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | 42.04 | 1.3119 | 2.3165 | 15.0314 | 12.3217 | 2.4686 | 38.20786 |
| 2 | 50 | not given | not given | 9.1922 | 4.2264 | 5.9225 | 8.1563 | 3.9232 | 63.01065 |
| 3 | 107 | 5.7 | 11.41 | 26.8651 | 4.7758 | 1.2084 | 5.5439 | 5.4176 | 70.88191 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.357 | 1.7 | 1.80458 / 25.5 | element 1 |
| 2 | 43.966 | 7.5 | 1.5186 / 69.9 | element 2 |
| 3 | 790.942 | 0.1 | air |  |
| 4 | 37.237 | 5 | 1.7481 / 52.3 | element 3 |
| 5 | 92.335 | d5 | air |  |
| 6 | 94.977 | 1.3 | 1.78797 / 47.5 | element 4, asphere |
| 7 | 12.884 | 5 | air |  |
| 8 | -55.179 | 2 | 1.78797 / 47.5 | element 5 |
| 9 | 21.41 | 4 | 1.64831 / 33.7 | element 6 |
| 10 | -33.668 | d10 | air |  |
| 11 | -18.911 | 1.3 | 1.7481 / 52.3 | element 7 |
| 12 | 51.636 | 2.9 | 1.80458 / 25.5 | element 8 |
| 13 | -59.587 | d13 | air |  |
| 14 | 47.752 | 3.2 | 1.51835 / 60.3 | element 9 |
| 15 | -38.918 | 0.1 | air |  |
| 16 | 26.142 | 4.8 | 1.51454 / 54.6 | element 10 |
| 17 | -27.534 | 1.5 | 1.80384 / 33.9 | element 11 |
| 18 | 286.264 | d18 | air |  |
| 19 | 45.814 | 4 | 1.5168 / 64.1 | element 12 |
| 20 | -40.022 | 0.5 | air |  |
| 21 | -586.603 | 2.1 | 1.79504 / 28.6 | element 13 |
| 22 | 15.189 | 6 | 1.61293 / 37 | element 14 |
| 23 | -32.548 | d23 | air |  |
| 24 | -16.722 | 1.5 | 1.78797 / 47.5 | element 15 |
| 25 | -30.017 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.083E-05 | -1.841E-09 | -1.003E-10 | 3.282E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.2082 | mm | 0.153 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 63.0114 | mm | 0.252 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 70.8812 | mm | 0.284 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands between the third and the fourth lens group. It does not say at what distance, so
  surface 14 next to it is used.
