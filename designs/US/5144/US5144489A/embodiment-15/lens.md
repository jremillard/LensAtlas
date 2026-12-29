# Zoom lens, 10 elements, 28.8 to 78.503 mm, f/4.1 to 11.2

- lens: US5144489A/embodiment-15
- source: US5144489A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 78.503
- f_number: 4.1 to 11.2
- half_field_deg: 36.1 to 15.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
and one aspheric surface. The focal length is 28.8 to 78.503 mm at f/4.1 to 11.2, with a half field
of 36.1 to 15.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.345 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.8005 | 4.1 | 36.1 | 11.9991 | 2.825244 |
| 2 | 47.001 | not given | not given | 5.6215 | 19.43958 |
| 3 | 78.5027 | 11.2 | 15.45 | 1.5718 | 48.209921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.971 | 2.3 | 1.72342 / 37.9 | element 1 |
| 2 | 27.854 | 2.7 | air |  |
| 3 | -22.23 | 1.6 | 1.84042 / 43.3 | element 2 |
| 4 | 51.474 | 2 | air |  |
| 5 | 25.157 | 1.1 | 1.80411 / 46.5 | element 3 |
| 6 | 11.054 | 4.1 | 1.51823 / 59 | element 4 |
| 7 | -31.668 | 0.2 | air |  |
| 8 | 21.715 | 4 | 1.51823 / 59 | element 5 |
| 9 | -10.792 | 1.1 | 1.79631 / 40.9 | element 6 |
| 10 | -16.642 | 2.69 | air |  |
| 11 | infinity | 1.2 | 1.54814 / 45.9 | element 7 |
| 12 | -71.806 | d12 | air |  |
| 13 | -20.681 | 3.3 | 1.78797 / 47.5 | element 8 |
| 14 | -12.645 | 2.5 | air |  |
| 15 | -10.815 | 1.2 | 1.86994 / 39.8 | element 9 |
| 16 | -25.89 | 2.9 | air |  |
| 17 | -15 | 1.3 | 1.49782 / 82.6 | element 10 |
| 18 | -114.79 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -4.35E-06 | 1.138E-07 | -6.877E-10 | 1.053E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8005 | mm | 0.115 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 47.001 | mm | 0.188 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 78.5027 | mm | 0.314 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
