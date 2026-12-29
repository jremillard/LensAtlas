# Zoom lens, 10 elements, 28.8 to 58.6 mm, f/4.1 to 8.3

- lens: US5144489A/embodiment-2
- source: US5144489A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 58.6
- f_number: 4.1 to 8.3
- half_field_deg: 36.15 to 20.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact wide-angle zoom lens". It has 10 elements
and one aspheric surface. The focal length is 28.8 to 58.6 mm at f/4.1 to 8.3, with a half field of
36.15 to 20.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.065 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.8001 | 4.1 | 36.15 | 11.6237 | 3.727121 |
| 2 | 40.0003 | not given | not given | 6.2244 | 15.339764 |
| 3 | 58.6001 | 8.3 | 20.45 | 1.8177 | 34.620848 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.706 | 3.3 | 1.7481 / 52.3 | element 1 |
| 2 | 31.963 | 3 | air |  |
| 3 | -32.819 | 2 | 1.84042 / 43.3 | element 2 |
| 4 | 11.367 | 8.6 | 1.57501 / 41.4 | element 3 |
| 5 | -39.26 | 0.6 | air |  |
| 6 | 24.508 | 2.4 | 1.6968 / 55.6 | element 4 |
| 7 | infinity | 0.5 | air |  |
| 8 | infinity | 3.6 | 1.51835 / 60.3 | element 5 |
| 9 | -12.156 | 1.7 | 1.86074 / 23 | element 6 |
| 10 | -17.739 | 2.13 | air |  |
| 11 | infinity | 1.2 | 1.75692 / 31.6 | element 7 |
| 12 | -104.455 | d12 | air |  |
| 13 | -19.677 | 3.3 | 1.80218 / 44.7 | element 8 |
| 14 | -14.016 | 2.5 | air |  |
| 15 | -12.984 | 1.4 | 1.80384 / 33.9 | element 9 |
| 16 | -18.925 | 2.8 | air |  |
| 17 | -12.6 | 1.3 | 1.62041 / 60.1 | element 10 |
| 18 | -87.211 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -3.287E-06 | 8.718E-08 | -6.13E-10 | 1.132E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8001 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 3.7307 | mm | 0.0149 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 40.0003 | mm | 0.16 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.3472 | mm | 0.0614 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 58.6001 | mm | 0.234 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.6384 | mm | 0.139 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the front and the rear part of the first lens
  group.
