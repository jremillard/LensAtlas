# Zoom lens, 17 elements, 17.55 to 82.49 mm, f/4 to 5.77

- lens: US7268954B2/embodiment-2
- source: US7268954B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 82.49
- f_number: 4 to 5.77
- half_field_deg: 37.85 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
using the same". It has 17 elements and one aspheric surface. The focal length is 17.55 to 82.49 mm
at f/4 to 5.77, with a half field of 37.85 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 4 | 37.85 | 2.15 | 14.25 | 4.28 | 0.8 | 8.51 | 37.990893 |
| 2 | 35 | not given | not given | 14.6 | 8.92 | 1.72 | 5.17 | 4.14 | 42.459712 |
| 3 | 82.49 | 5.77 | 9.4 | 29.74 | 2.92 | 1.74 | 8.72 | 0.59 | 40.349692 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.09 | 1.4 | 1.8467 / 23.8 | element 1 |
| 2 | 40.67 | 7.75 | 1.6031 / 60.6 | element 2 |
| 3 | 245.554 | 0.12 | air |  |
| 4 | 38.039 | 5.6 | 1.734 / 51.5 | element 3 |
| 5 | 95.781 | d5 | air |  |
| 6 | 37.381 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 8.805 | 5.02 | air |  |
| 8 | -63.493 | 1 | 1.883 / 40.8 | element 5 |
| 9 | 34.473 | 0.15 | air |  |
| 10 | 16.938 | 5.5 | 1.8052 / 25.4 | element 6 |
| 11 | -90.122 | 0.72 | air |  |
| 12 | -28.71 | 1 | 1.804 / 46.6 | element 7 |
| 13 | 1023.879 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -64.12 | 0.8 | 1.72 / 50.2 | element 8 |
| 16 | 16.736 | 2.85 | 1.4875 / 70.2 | element 9 |
| 17 | -21.455 | 0.15 | air |  |
| 18 | 21.22 | 4.3 | 1.4875 / 70.2 | element 10 |
| 19 | -11.251 | 0.9 | 1.6889 / 31.1 | element 11 |
| 20 | -17.478 | d20 | air |  |
| 21 | -253.454 | 2 | 1.8467 / 23.9 | element 12 |
| 22 | -17.453 | 0.8 | 1.762 / 40.1 | element 13 |
| 23 | 39.012 | 8.7 | air |  |
| 24 | -13.222 | 1.2 | 1.6031 / 60.6 | element 14 |
| 25 | -20.538 | d25 | air |  |
| 26 | 111.866 | 6 | 1.5831 / 59.4 | element 15, asphere |
| 27 | -27.129 | 2.01 | air |  |
| 28 | 111.912 | 6 | 1.4875 / 70.2 | element 16 |
| 29 | -22.245 | 2.1 | 1.8467 / 23.8 | element 17 |
| 30 | -51.38 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 26 | -10.26 | -2.115E-06 | 2.291E-08 | -2.042E-10 | 7.843E-13 | -1.184E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 82.49 | mm | 0.33 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
