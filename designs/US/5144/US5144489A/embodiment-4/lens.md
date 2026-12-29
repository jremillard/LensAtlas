# Zoom lens, 10 elements, 28.8 to 68.501 mm, f/4.1 to 9.8

- lens: US5144489A/embodiment-4
- source: US5144489A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 68.501
- f_number: 4.1 to 9.8
- half_field_deg: 36.15 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
and one aspheric surface. The focal length is 28.8 to 68.501 mm at f/4.1 to 9.8, with a half field
of 36.15 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.2 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.8002 | 4.1 | 36.15 | 12.2254 | 3.16294 |
| 2 | 44.0006 | not given | not given | 5.8415 | 18.276748 |
| 3 | 68.5013 | 9.8 | 17.7 | 1.5153 | 42.642701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.509 | 3.3 | 1.67025 / 57.5 | element 1 |
| 2 | 30.282 | 3.2 | air |  |
| 3 | -32.379 | 2 | 1.84042 / 43.3 | element 2 |
| 4 | 11.335 | 8.6 | 1.57501 / 41.4 | element 3 |
| 5 | -38.801 | 0.6 | air |  |
| 6 | 24.911 | 2.4 | 1.6968 / 55.6 | element 4 |
| 7 | infinity | 0.5 | air |  |
| 8 | infinity | 4 | 1.50137 / 56.4 | element 5 |
| 9 | -11.12 | 1.3 | 1.86074 / 23 | element 6 |
| 10 | -16.119 | 2.4 | air |  |
| 11 | infinity | 1.2 | 1.86074 / 23 | element 7 |
| 12 | -118.782 | d12 | air |  |
| 13 | -17.401 | 3.3 | 1.80218 / 44.7 | element 8 |
| 14 | -12.731 | 2.5 | air |  |
| 15 | -11.868 | 1.4 | 1.80384 / 33.9 | element 9 |
| 16 | -18 | 2.8 | air |  |
| 17 | -12.6 | 1.3 | 1.62041 / 60.1 | element 10 |
| 18 | -77.705 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -8.892E-06 | 1.322E-07 | -7.632E-10 | 1.216E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8002 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.159 | mm | 0.0144 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 44.0006 | mm | 0.176 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 18.2675 | mm | 0.0731 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68.5013 | mm | 0.274 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.62 | mm | 0.17 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
