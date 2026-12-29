# Zoom lens, 11 elements, 30.806 to 78.501 mm, f/4.1 to 10.4

- lens: US5144489A/embodiment-8
- source: US5144489A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.806 to 78.501
- f_number: 4.1 to 10.4
- half_field_deg: 34.5 to 15.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 11 elements
and one aspheric surface. The focal length is 30.806 to 78.501 mm at f/4.1 to 10.4, with a half
field of 34.5 to 15.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.36 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d19 |
|---|---|---|---|---|---|
| 1 | 30.8057 | 4.1 | 34.5 | 12.1357 | 3.969468 |
| 2 | 50.0057 | not given | not given | 5.4248 | 22.015024 |
| 3 | 78.5012 | 10.4 | 15.45 | 1.5163 | 48.791165 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.551 | 3 | 1.6172 / 54 | element 1 |
| 2 | 49.176 | 2.1 | air |  |
| 3 | -24.049 | 1.6 | 1.80411 / 46.5 | element 2 |
| 4 | 121.58 | 2 | air |  |
| 5 | -132.357 | 1.1 | 1.78797 / 47.5 | element 3 |
| 6 | 10.198 | 4.1 | 1.65844 / 50.8 | element 4 |
| 7 | -32.482 | 0.2 | air |  |
| 8 | 20.505 | 4 | 1.51454 / 54.6 | element 5 |
| 9 | -10.498 | 1.1 | 1.79504 / 28.6 | element 6 |
| 10 | -15.98 | 2.72 | air |  |
| 11 | infinity | 1.2 | 1.71736 / 29.5 | element 7 |
| 12 | -98.996 | d12 | air |  |
| 13 | -22.54 | 3.3 | 1.7481 / 52.3 | element 8 |
| 14 | -13.009 | 2.5 | air |  |
| 15 | -10.996 | 1.5 | 1.80411 / 46.5 | element 9 |
| 16 | -24.8 | 0.03 | 1.49712 / 55.9 | element 10 |
| 17 | -29.117 | 2.6 | air | asphere |
| 18 | -17 | 1.3 | 1.62041 / 60.1 | element 11 |
| 19 | -77.703 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -9.6E-06 | 2.188E-07 | -2.96E-09 | 6.426E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8057 | mm | 0.123 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.9725 | mm | 0.0159 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 50.0057 | mm | 0.2 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.0236 | mm | 0.0881 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 78.5012 | mm | 0.314 | printed | lens table of Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.8141 | mm | 0.195 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
