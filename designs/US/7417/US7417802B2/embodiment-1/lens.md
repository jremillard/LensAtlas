# Zoom lens, 21 elements, 1 to 5.84 mm, f/1.66 to 2.66

- lens: US7417802B2/embodiment-1
- source: US7417802B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.84
- f_number: 1.66 to 2.66
- half_field_deg: 41.25 to 8.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 21 elements and 2 aspheric surfaces. The focal length is 1 to 5.84 mm at f/1.66
to 2.66, with a half field of 41.25 to 8.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 | d22 | d29 | d34 | d40 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 41.25 | 0.29 | 8.3 | 1.82 | 1.15 | 0.153972 |
| 2 | 3.93 | not given | not given | 6.37 | 2.22 | 1.32 | 1.65 | 0.158917 |
| 3 | 5.84 | 2.66 | 8.55 | 7.53 | 1.06 | 1.83 | 1.14 | 0.158739 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.728 | 0.94 | 1.712995 / 53.9 | element 1 |
| 2 | 8.844 | 4.12 | air |  |
| 3 | -834.144 | 0.76 | 1.719995 / 50.2 | element 2 |
| 4 | 20.789 | 1.52 | air |  |
| 5 | 75.948 | 1.75 | 1.84666 / 23.9 | element 3 |
| 6 | -26.57 | 3.79 | air |  |
| 7 | 18.49 | 2.89 | 1.603112 / 60.6 | element 4 |
| 8 | -18.49 | 0.66 | air |  |
| 9 | -248.62 | 0.58 | 1.84666 / 23.9 | element 5 |
| 10 | 10.085 | 0.36 | air |  |
| 11 | 13.077 | 1.78 | 1.48749 / 70.2 | element 6 |
| 12 | -45.518 | 0.06 | air |  |
| 13 | 9.697 | 1.55 | 1.719995 / 50.2 | element 7 |
| 14 | 405.903 | d14 | air |  |
| 15 | 11.623 | 0.29 | 1.882997 / 40.8 | element 8 |
| 16 | 2.651 | 0.99 | air |  |
| 17 | -22.93 | 1.2 | 1.808095 / 22.8 | element 9 |
| 18 | -3.673 | 0.5 | 1.8596 / 40.4 | element 10 |
| 19 | 6.115 | 0.5 | air | asphere |
| 20 | 5.964 | 1.13 | 1.60342 / 38 | element 11 |
| 21 | -5.964 | 0.2 | 1.882997 / 40.8 | element 12 |
| 22 | -10.871 | d22 | air |  |
| 23 | infinity | 1.4 | air | stop |
| 24 | -5.867 | 0.23 | 1.638539 / 55.4 | element 13 |
| 25 | 4.07 | 1.14 | 1.68329 / 31.4 | element 14 |
| 26 | -18.373 | 1.86 | air | asphere |
| 27 | 30.383 | 1.61 | 1.548141 / 45.8 | element 15 |
| 28 | -4.309 | 0.29 | 2.0033 / 28.3 | element 16 |
| 29 | -7.062 | d29 | air |  |
| 30 | 137.286 | 0.73 | 1.622992 / 58.2 | element 17 |
| 31 | -11.175 | 0.06 | air |  |
| 32 | 11.578 | 0.29 | 1.84666 / 23.9 | element 18 |
| 33 | 5.964 | 1.49 | 1.48749 / 70.2 | element 19 |
| 34 | -12.755 | d34 | air |  |
| 35 | 11.547 | 0.85 | 1.48749 / 70.2 | element 20 |
| 36 | -8.906 | 0.26 | 1.647689 / 33.8 | element 21 |
| 37 | -114.307 | 1.75 | air |  |
| 38 | infinity | 5.85 | 1.58913 / 61.2 |  |
| 39 | infinity | 1.1 | 1.51633 / 64.2 |  |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.957065 | -1.80926E-03 | -4.75705E-05 | 0 |
| 26 | -21.5005 | 5.86862E-04 | 2.13598E-05 | -7.76637E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 3.93 | mm | 0.0157 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 5.84 | mm | 0.0234 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
