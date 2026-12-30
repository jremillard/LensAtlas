# Zoom lens, 10 elements, 4.766 to 46.756 mm, f/1.854 to 2.714

- lens: US5396367A/embodiment-6
- source: US5396367A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.766 to 46.756
- f_number: 1.854 to 2.714
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens assembly". It has
10 elements and 3 aspheric surfaces. The focal length is 4.766 to 46.756 mm at f/1.854 to 2.714. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d5 | d10 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.766 | 2000 | 1.854 | 0.8 | 14.536 | 5.708 | 2.011 | 3.916935 |
| 2 | 25.545 | 2000 | 2.27 | 10.613 | 4.723 | 1.229 | 6.49 | 3.884573 |
| 3 | 46.756 | 2000 | 2.714 | 13.356 | 1.98 | 4.613 | 3.106 | 3.904117 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.099 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 18.52 | 5.1 | 1.58913 / 61.2 | element 2 |
| 3 | -62.45 | 0.12 | air |  |
| 4 | 14.908 | 2.7 | 1.60311 / 60.7 | element 3 |
| 5 | 38.64 | d5 | air |  |
| 6 | 38.64 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 5.694 | 2.13 | air |  |
| 8 | -6.668 | 0.8 | 1.66547 / 55.2 | element 5 |
| 9 | 6.668 | 1.9 | 1.79927 / 24.5 | element 6 |
| 10 | 82.608 | d10 | air |  |
| 11 | 7.437 | 3.2 | 1.60602 / 57.4 | element 7, asphere |
| 12 | -16.418 | 1.29 | air | asphere |
| 13 | 34.28 | 0.6 | 1.80518 / 25.5 | element 8 |
| 14 | 8.417 | d14 | air |  |
| 15 | 9.268 | 0.8 | 1.80518 / 25.5 | element 9 |
| 16 | 6.116 | 2.9 | 1.60602 / 57.4 | element 10 |
| 17 | -26.443 | d17 | air | asphere |
| 18 | infinity | 4 | 1.51633 / 64.1 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.897657 | -9.3807E-05 | -1.90203E-06 | 1.40979E-07 | -3.98412E-09 |
| 12 | -4.56501 | 1.0783E-04 | -5.38185E-06 | 2.75671E-07 | -7.14998E-09 |
| 17 | 8.31235 | 2.75578E-04 | 7.19498E-06 | -3.28682E-07 | 1.03774E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.766 | mm | 0.0191 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 25.545 | mm | 0.102 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 46.756 | mm | 0.187 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the only table of spaces for this embodiment is headed "Object at 2 meters away".
- Misprint corrected: the space behind surface 17 is 6.490 at the second position, the patent text
  has 5.490. With it the image of an object at 2 m stays at the same place as in the other two
  positions, and the sum with the space behind surface 14 is 7.719 as there.
- The table was read by an AI from the text of the patent and traced before it was taken.
