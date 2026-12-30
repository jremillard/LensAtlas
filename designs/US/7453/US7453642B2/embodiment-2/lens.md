# Zoom lens, 18 elements, 17.51 to 82.45 mm, f/4.1 to 5.77

- lens: US7453642B2/embodiment-2
- source: US7453642B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.51 to 82.45
- f_number: 4.1 to 5.77
- half_field_deg: 37.7 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 18 elements and 2 aspheric surfaces. The focal length is 17.51 to 82.45 mm
at f/4.1 to 5.77, with a half field of 37.7 to 9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.51 | 4.1 | 37.7 | 2.6 | 19.38 | 1.47 | 9.94 | 36.956104 |
| 2 | not given | not given | not given | 19.38 | 7.27 | 6.61 | 4.8 | 45.312249 |
| 3 | 82.45 | 5.77 | 9.1 | 35.18 | 1.69 | 9.64 | 1.77 | 48.111412 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.785 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 53.29 | 7.4 | 1.7725 / 49.6 | element 2 |
| 3 | 1231.404 | 0.12 | air |  |
| 4 | 46.025 | 4.3 | 1.734 / 51.5 | element 3 |
| 5 | 97.332 | d5 | air |  |
| 6 | 85.432 | 0.05 | 1.52421 / 51.4 | element 4, asphere |
| 7 | 75.79 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 12.401 | 5.63 | air |  |
| 9 | -53.76 | 1 | 1.7725 / 49.6 | element 6 |
| 10 | 22.931 | 0.15 | air |  |
| 11 | 18.706 | 5.1 | 1.74077 / 27.8 | element 7 |
| 12 | -42.374 | 0.6 | air |  |
| 13 | -27.795 | 1.2 | 1.6968 / 55.5 | element 8 |
| 14 | -515.097 | d14 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 32.734 | 1.2 | 1.83481 / 42.7 | element 9 |
| 17 | 14.965 | 3 | 1.48749 / 70.2 | element 10 |
| 18 | -56.078 | 0.15 | air |  |
| 19 | 22.894 | 3.11 | 1.48749 / 70.2 | element 11 |
| 20 | -22.753 | 1.2 | 1.84666 / 23.9 | element 12 |
| 21 | -29.426 | d21 | air |  |
| 22 | -51.462 | 2 | 1.84666 / 23.9 | element 13 |
| 23 | -16.056 | 0.8 | 1.72342 / 38 | element 14 |
| 24 | 63.175 | 4.5 | air |  |
| 25 | -17.145 | 1.2 | 1.61272 / 58.7 | element 15 |
| 26 | -29.662 | d26 | air |  |
| 27 | 97.139 | 5.8 | 1.58313 / 59.4 | element 16 |
| 28 | -21.571 | 0.51 | air | asphere |
| 29 | 1643.873 | 4.2 | 1.497 / 81.5 | element 17 |
| 30 | -27.147 | 1.2 | air |  |
| 31 | -19.517 | 1.5 | 1.84666 / 23.9 | element 18 |
| 32 | -40.237 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -29.7172 | 1.3541E-05 | -2.4478E-08 | -4.0312E-11 | 1.7289E-13 |
| 28 | 0.03966 | 6.6435E-06 | -1.2655E-10 | 1.2782E-11 | -3.6919E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.51 | mm | 0.07 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 82.45 | mm | 0.33 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- The patent prints the two fields in the reverse order: "2w = 18.2 to 75.40" for 17.51 to 82.45 mm.
  It prints 35 mm for position 2. The printed spaces give 40.6 mm, with the lens in focus.
