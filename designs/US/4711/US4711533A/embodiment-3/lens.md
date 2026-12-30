# Zoom lens, 9 elements, 35.9 to 67.7 mm, f/2.9 to 3.6

- lens: US4711533A/embodiment-3
- source: US4711533A
- example: Embodiment 3, in text.md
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
| 1 | 35.9 | 2.9 | not given | 43.079 | 43.618447 |
| 2 | 50 | not given | not given | 17.213 | 52.270657 |
| 3 | 67.7 | 3.6 | not given | 0.103 | 63.039657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.9267 | 1.957 | 1.72916 / 54.68 | element 1 |
| 2 | 27.2093 | 9.691 | air |  |
| 3 | -195.5763 | 1.595 | 1.64 / 60.09 | element 2 |
| 4 | 59.6287 | 3.827 | air |  |
| 5 | 47.8307 | 4.646 | 1.834 / 37.16 | element 3 |
| 6 | 190.9372 | d6 | air |  |
| 7 | 54.411 | 2.2 | 1.49216 / 57.5 | element 4, asphere |
| 8 | 267.1341 | 0.1 | air |  |
| 9 | 31.9972 | 4.503 | 1.617 / 62.79 | element 5 |
| 10 | -192.6994 | 3.763 | air |  |
| 11 | 40.0207 | 4.334 | 1.7432 / 49.31 | element 6 |
| 12 | -66.5344 | 1.003 | 1.7495 / 35.27 | element 7 |
| 13 | 54.6416 | 1.442 | air |  |
| 14 | 166.6187 | 1.022 | 1.7847 / 26.22 | element 8 |
| 15 | 20.7878 | 5.174 | air |  |
| 16 | -158.8882 | 4.851 | 1.68893 / 31.08 | element 9 |
| 17 | -35.7676 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -5.8793E-06 | -3.6783E-09 | -3.2798E-12 | -2.0737E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the diaphragm is in the rear lens group (surfaces 7 to 17), behind the
  aspheric surface. The table does not give its place.
