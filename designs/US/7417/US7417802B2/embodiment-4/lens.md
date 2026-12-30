# Zoom lens, 20 elements, 1 to 5.84 mm, f/1.68 to 2.65

- lens: US7417802B2/embodiment-4
- source: US7417802B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.84
- f_number: 1.68 to 2.65
- half_field_deg: 41.25 to 8.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 20 elements and 2 aspheric surfaces. The focal length is 1 to 5.84 mm at f/1.68
to 2.65, with a half field of 41.25 to 8.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d14 | d22 | d28 | d33 | d39 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.68 | 41.25 | 0.29 | 9.49 | 1.46 | 1.87 | 0.448994 |
| 2 | 3.95 | not given | not given | 7.36 | 2.43 | 0.77 | 2.55 | 0.456662 |
| 3 | 5.84 | 2.65 | 8.55 | 8.71 | 1.08 | 1.17 | 2.16 | 0.451606 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.227 | 0.94 | 1.772499 / 49.6 | element 1 |
| 2 | 9.75 | 4.35 | air |  |
| 3 | -53.303 | 0.76 | 1.638539 / 55.4 | element 2 |
| 4 | 20.328 | 2.29 | air |  |
| 5 | 211.98 | 1.9 | 1.84666 / 23.9 | element 3 |
| 6 | -20.32 | 4.31 | air |  |
| 7 | 19.94 | 2.83 | 1.603112 / 60.6 | element 4 |
| 8 | -19.94 | 0.88 | air |  |
| 9 | -938.652 | 0.58 | 1.84666 / 23.9 | element 5 |
| 10 | 10.223 | 0.39 | air |  |
| 11 | 14.337 | 1.45 | 1.48749 / 70.2 | element 6 |
| 12 | -142.318 | 0.06 | air |  |
| 13 | 9.842 | 1.45 | 1.696797 / 55.5 | element 7 |
| 14 | 590.969 | d14 | air |  |
| 15 | 11.796 | 0.29 | 1.882997 / 40.8 | element 8 |
| 16 | 2.928 | 0.96 | air |  |
| 17 | -110.824 | 1.4 | 1.808095 / 22.8 | element 9 |
| 18 | -4.808 | 0.47 | 1.84862 / 40 | element 10 |
| 19 | 6.221 | 0.42 | air | asphere |
| 20 | 5.47 | 1.02 | 1.60342 / 38 | element 11 |
| 21 | -7.007 | 0.23 | 1.882997 / 40.8 | element 12 |
| 22 | -19.59 | d22 | air |  |
| 23 | infinity | 2.44 | air | stop |
| 24 | -5.647 | 0.23 | 1.638539 / 55.4 | element 13 |
| 25 | 5.647 | 1.14 | 1.68329 / 31.4 | element 14 |
| 26 | -18.563 | 2.14 | air | asphere |
| 27 | 77.058 | 1.17 | 1.496999 / 81.5 | element 15 |
| 28 | -8.491 | d28 | air |  |
| 29 | 26.207 | 0.73 | 1.603112 / 60.6 | element 16 |
| 30 | -17.547 | 0.06 | air |  |
| 31 | 14.49 | 0.29 | 1.84666 / 23.9 | element 17 |
| 32 | 6.816 | 1.58 | 1.496999 / 81.6 | element 18 |
| 33 | -13.363 | d33 | air |  |
| 34 | 15.647 | 0.85 | 1.48749 / 70.2 | element 19 |
| 35 | -8.463 | 0.26 | 1.698947 / 30.1 | element 20 |
| 36 | -32.7 | 1.46 | air |  |
| 37 | infinity | 5.84 | 1.58913 / 61.2 |  |
| 38 | infinity | 1.1 | 1.51633 / 64.2 |  |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 1.36203 | -1.54961E-03 | -5.12136E-05 | 0 |
| 26 | -4.82085 | 1.07535E-03 | 1.96665E-05 | -6.81464E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 3.95 | mm | 0.0158 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 5.84 | mm | 0.0234 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
