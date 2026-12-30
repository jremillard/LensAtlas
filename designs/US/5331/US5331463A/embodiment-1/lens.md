# Zoom lens, 16 elements, 28.9 to 102 mm, f/4.5 to 7.62

- lens: US5331463A/embodiment-1
- source: US5331463A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 102
- f_number: 4.5 to 7.62
- half_field_deg: 36.82 to 11.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 16
elements and one aspheric surface. The focal length is 28.9 to 102 mm at f/4.5 to 7.62, with a half
field of 36.82 to 11.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d26 | d31 |
|---|---|---|---|---|---|---|
| 1 | 28.9 | 4.5 | 36.82 | 1.5 | 15.852 | 9.046997 |
| 2 | 54.44 | not given | not given | 16.298 | 7.073 | 33.491055 |
| 3 | 102 | 7.625 | 11.97 | 22.421 | 1.53 | 80.521762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.7804 | 1.2 | 1.741 / 52.68 | element 1 |
| 2 | 34.8076 | 6.985 | air |  |
| 3 | 38.8887 | 3.3406 | 1.53172 / 48.9 | element 2 |
| 4 | 142.769 | 1.75 | air |  |
| 5 | -194.624 | 1 | 1.834 / 37.16 | element 3 |
| 6 | 38.0459 | 0.352 | air |  |
| 7 | 43.6383 | 3.4187 | 1.65844 / 50.86 | element 4 |
| 8 | -730.7292 | 0.15 | air |  |
| 9 | 32.2002 | 5.246 | 1.51823 / 58.96 | element 5 |
| 10 | -96.2536 | d10 | air |  |
| 11 | -498.711 | 1 | 1.7859 / 44.18 | element 6 |
| 12 | 15.084 | 0.841 | air |  |
| 13 | 24.163 | 2.764 | 1.7847 / 26.22 | element 7 |
| 14 | -102.9802 | 3.912 | air |  |
| 15 | -14.3361 | 1.11 | 1.6583 / 53.44 | element 8 |
| 16 | -16.3753 | 4.961 | air |  |
| 17 | infinity | 3.6 | air | stop |
| 18 | -79.9489 | 2.13 | 1.6668 / 33.04 | element 9 |
| 19 | -51.9241 | 0.5 | air |  |
| 20 | -555.586 | 3.049 | 1.51454 / 54.69 | element 10 |
| 21 | -26.8298 | 0.12 | air |  |
| 22 | 103.1734 | 0.65 | 1.80518 / 25.43 | element 11 |
| 23 | 17.2071 | 5.415 | 1.60729 / 59.38 | element 12 |
| 24 | -26.0457 | 1.25 | air |  |
| 25 | -21.6894 | 0.878 | 1.7725 / 49.66 | element 13 |
| 26 | -22.7792 | d26 | air |  |
| 27 | -54.887 | 3.317 | 1.78472 / 25.71 | element 14 |
| 28 | -22.2644 | 2.497 | air |  |
| 29 | -15.6872 | 0.36 | 1.52492 / 51.77 | element 15, asphere |
| 30 | -16.8658 | 1.32 | 1.7725 / 49.66 | element 16 |
| 31 | 62.576 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 29 | 0 | 3.0618E-05 | 1.0777E-07 | -1.8514E-10 | 2.0423E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 54.44 | mm | 0.218 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
