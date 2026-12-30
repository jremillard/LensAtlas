# Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6

- lens: US4711533A/embodiment-2
- source: US4711533A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 67.7
- f_number: 2.9 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Standard zoom lens system having a large
aperture ratio". It has 9 elements and one aspheric surface. The focal length is 35.9 to 67.7 mm at
f/2.9 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 |
|---|---|---|---|---|---|
| 1 | 35.9 | 2.9 | not given | 50.617 | 45.737453 |
| 2 | 50 | not given | not given | 20.684 | 54.157347 |
| 3 | 67.7 | 3.6 | not given | 0.8 | 64.699957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.0072 | 1.877 | 1.6968 / 55.52 | element 1 |
| 2 | 30.1373 | 8.5 | air |  |
| 3 | -156.6003 | 1.388 | 1.6516 / 58.52 | element 2 |
| 4 | 57.6863 | 4.145 | air |  |
| 5 | 52.9905 | 5.098 | 1.79952 / 42.24 | element 3 |
| 6 | -2340.4491 | d6 | air |  |
| 7 | 63.0732 | 1.962 | 1.49216 / 57.5 | element 4, asphere |
| 8 | 117.8839 | 0.043 | air |  |
| 9 | 32.6381 | 4.964 | 1.617 / 62.79 | element 5 |
| 10 | -95.5132 | 3.172 | air |  |
| 11 | 58.4663 | 4.511 | 1.72 / 50.25 | element 6 |
| 12 | -43.8854 | 1.31 | 1.7495 / 35.27 | element 7 |
| 13 | 60.9263 | 3.002 | air |  |
| 14 | 102.9736 | 0.972 | 1.74077 / 27.79 | element 8 |
| 15 | 22.6684 | 4.364 | air |  |
| 16 | -75.2193 | 3.655 | 1.6668 / 33.04 | element 9 |
| 17 | -30.2374 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -8.4842E-06 | -5.6384E-09 | -5.675E-12 | -8.7779E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is in the rear lens group (surfaces 7 to 17), behind the
  aspheric surface. The table does not give its place.
