# Zoom lens, 21 elements, 1 to 7.64 mm, f/1.66 to 2.95

- lens: US7417802B2/embodiment-5
- source: US7417802B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.64
- f_number: 1.66 to 2.95
- half_field_deg: 41.25 to 6.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 21 elements and 2 aspheric surfaces. The focal length is 1 to 7.64 mm at f/1.66
to 2.95, with a half field of 41.25 to 6.55 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.66 | 41.25 | 0.29 | 9.03 | 1.81 | 1.31 | 0.159361 |
| 2 | 4.73 | not given | not given | 7.11 | 2.2 | 1.18 | 1.93 | 0.166386 |
| 3 | 7.64 | 2.95 | 6.55 | 8.41 | 0.91 | 2.07 | 1.05 | 0.163401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.588 | 0.93 | 1.712995 / 53.9 | element 1 |
| 2 | 9.071 | 4.19 | air |  |
| 3 | 1747.387 | 0.76 | 1.719995 / 50.2 | element 2 |
| 4 | 22.573 | 1.48 | air |  |
| 5 | 77.437 | 1.78 | 1.84666 / 23.9 | element 3 |
| 6 | -25.177 | 3.9 | air |  |
| 7 | 18.577 | 2.98 | 1.603112 / 60.6 | element 4 |
| 8 | -18.577 | 0.25 | air |  |
| 9 | -205.801 | 0.58 | 1.84666 / 23.9 | element 5 |
| 10 | 10.137 | 0.4 | air |  |
| 11 | 13.449 | 1.78 | 1.48749 / 70.2 | element 6 |
| 12 | -66.098 | 0.06 | air |  |
| 13 | 9.857 | 1.58 | 1.719995 / 50.2 | element 7 |
| 14 | 460.45 | d14 | air |  |
| 15 | 11.11 | 0.29 | 1.882997 / 40.8 | element 8 |
| 16 | 2.652 | 1.05 | air |  |
| 17 | -25.71 | 1.2 | 1.808095 / 22.8 | element 9 |
| 18 | -3.602 | 0.5 | 1.8596 / 40.4 | element 10 |
| 19 | 5.81 | 0.5 | air | asphere |
| 20 | 5.695 | 1.14 | 1.60342 / 38 | element 11 |
| 21 | -5.695 | 0.2 | 1.882997 / 40.8 | element 12 |
| 22 | -11.597 | d22 | air |  |
| 23 | infinity | 1.06 | air | stop |
| 24 | -6.017 | 0.23 | 1.638539 / 55.4 | element 13 |
| 25 | 4.38 | 1.14 | 1.68329 / 31.4 | element 14 |
| 26 | -18.056 | 1.84 | air | asphere |
| 27 | 27.2 | 1.61 | 1.548141 / 45.8 | element 15 |
| 28 | -4.307 | 0.29 | 2.0033 / 28.3 | element 16 |
| 29 | -7.07 | d29 | air |  |
| 30 | 140.48 | 0.73 | 1.622992 / 58.2 | element 17 |
| 31 | -11.298 | 0.06 | air |  |
| 32 | 11.963 | 0.29 | 1.84666 / 23.9 | element 18 |
| 33 | 6.1 | 1.49 | 1.48749 / 70.2 | element 19 |
| 34 | -13.286 | d34 | air |  |
| 35 | 12.235 | 0.85 | 1.48749 / 70.2 | element 20 |
| 36 | -8.964 | 0.26 | 1.647689 / 33.8 | element 21 |
| 37 | -90.929 | 1.75 | air |  |
| 38 | infinity | 5.84 | 1.58913 / 61.2 |  |
| 39 | infinity | 1.1 | 1.51633 / 64.2 |  |
| 40 | infinity | d40 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0.727547 | -1.74498E-03 | -4.15999E-05 | 0 |
| 26 | -21.1922 | 4.97721E-04 | 2.2462E-05 | -1.74512E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 4.73 | mm | 0.0189 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 7.64 | mm | 0.0306 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
