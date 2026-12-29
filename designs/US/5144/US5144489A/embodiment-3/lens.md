# Zoom lens, 10 elements, 28.8 to 63.501 mm, f/4.1 to 9

- lens: US5144489A/embodiment-3
- source: US5144489A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 63.501
- f_number: 4.1 to 9
- half_field_deg: 36.15 to 19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
and one aspheric surface. The focal length is 28.8 to 63.501 mm at f/4.1 to 9, with a half field of
36.15 to 19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.22 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.8002 | 4.1 | 36.15 | 11.9532 | 3.422641 |
| 2 | 42.0004 | not given | not given | 6.0443 | 16.767094 |
| 3 | 63.5013 | 9 | 19 | 1.6792 | 38.498685 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.953 | 3.3 | 1.7481 / 52.3 | element 1 |
| 2 | 29.483 | 3.2 | air |  |
| 3 | -32.528 | 2 | 1.84042 / 43.3 | element 2 |
| 4 | 11.289 | 8.6 | 1.57501 / 41.4 | element 3 |
| 5 | -38.408 | 0.6 | air |  |
| 6 | 25.045 | 2.4 | 1.6968 / 55.6 | element 4 |
| 7 | infinity | 0.5 | air |  |
| 8 | infinity | 3.6 | 1.51823 / 59 | element 5 |
| 9 | -11.569 | 1.7 | 1.86074 / 23 | element 6 |
| 10 | -16.99 | 2.44 | air |  |
| 11 | infinity | 1.2 | 1.7552 / 27.6 | element 7 |
| 12 | -104.218 | d12 | air |  |
| 13 | -18.297 | 3.3 | 1.80218 / 44.7 | element 8 |
| 14 | -13.294 | 2.5 | air |  |
| 15 | -12.299 | 1.4 | 1.80384 / 33.9 | element 9 |
| 16 | -18 | 2.8 | air |  |
| 17 | -12.6 | 1.3 | 1.62041 / 60.1 | element 10 |
| 18 | -88.747 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -7.999E-06 | 1.303E-07 | -7.531E-10 | 1.224E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8002 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.4257 | mm | 0.0144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 42.0004 | mm | 0.168 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.7743 | mm | 0.0671 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 63.5013 | mm | 0.254 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 38.5169 | mm | 0.154 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
