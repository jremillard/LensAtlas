# Zoom lens, 11 elements, 30.807 to 78.51 mm, f/4.1 to 10.4

- lens: US5144489A/embodiment-9
- source: US5144489A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.807 to 78.51
- f_number: 4.1 to 10.4
- half_field_deg: 34.45 to 15.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 11 elements
and one aspheric surface. The focal length is 30.807 to 78.51 mm at f/4.1 to 10.4, with a half field
of 34.45 to 15.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.365 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d19 |
|---|---|---|---|---|---|
| 1 | 30.8069 | 4.1 | 34.45 | 12.1718 | 4.015684 |
| 2 | 50.009 | not given | not given | 5.4609 | 22.06731 |
| 3 | 78.5095 | 10.4 | 15.45 | 1.5524 | 48.859884 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.771 | 3 | 1.53172 / 49 | element 1 |
| 2 | 80.103 | 1.9 | air |  |
| 3 | -24.939 | 1.6 | 1.79668 / 45.4 | element 2 |
| 4 | 94.807 | 2 | air |  |
| 5 | -70.034 | 1.1 | 1.78797 / 47.5 | element 3 |
| 6 | 10.42 | 4.1 | 1.65844 / 50.8 | element 4 |
| 7 | -29.415 | 0.2 | air |  |
| 8 | 20.544 | 4 | 1.51454 / 54.6 | element 5 |
| 9 | -10.402 | 1.1 | 1.79504 / 28.6 | element 6 |
| 10 | -15.873 | 2.73 | air |  |
| 11 | infinity | 1.2 | 1.6727 / 32.2 | element 7 |
| 12 | -92.833 | d12 | air |  |
| 13 | -22.852 | 3.3 | 1.79668 / 45.4 | element 8 |
| 14 | -13.392 | 2.5 | air |  |
| 15 | -11.286 | 1.5 | 1.84042 / 43.3 | element 9 |
| 16 | -24.8 | 0.03 | 1.49712 / 55.9 | element 10 |
| 17 | -29.117 | 2.6 | air | asphere |
| 18 | -17 | 1.3 | 1.64 / 60 | element 11 |
| 19 | -75.985 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -8.055E-06 | 1.774E-07 | -2.356E-09 | 3.921E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8069 | mm | 0.123 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.0166 | mm | 0.0161 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 50.009 | mm | 0.2 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.0691 | mm | 0.0883 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 78.5095 | mm | 0.314 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.8634 | mm | 0.195 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
