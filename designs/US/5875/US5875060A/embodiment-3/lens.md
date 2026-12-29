# Zoom lens, 5 elements, 95 to 150 mm, f/8.8 to 13.9

- lens: US5875060A/embodiment-3
- source: US5875060A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 95 to 150
- f_number: 8.8 to 13.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 95 to 150 mm at f/8.8 to 13.9. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 |
|---|---|---|---|---|---|
| 1 | 95 | 8.8 | not given | 13.459 | 105.9279 |
| 2 | 119 | 11.02 | not given | 6.881 | 124.966479 |
| 3 | 150 | 13.9 | not given | 1.501 | 149.552329 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -178.959 | 1.22 | 1.58913 / 61.11 | element 1 |
| 2 | 21.149 | 3.5 | air |  |
| 3 | 24.15 | 4.02 | 1.5251 / 56.38 | element 2 |
| 4 | 66.279 | 3.5 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 40.35 | 6.12 | 1.48749 / 70.44 | element 3 |
| 7 | -211.119 | 0.2 | air |  |
| 8 | 61.574 | 8.13 | 1.5168 / 64.2 | element 4 |
| 9 | -86.966 | 5.43 | air |  |
| 10 | 51.282 | 2.91 | 1.5834 / 30.23 | element 5, asphere |
| 11 | 24.437 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | -2.1224E-05 | -1.4943E-07 | 1.6887E-09 | -9.3263E-12 | 2.2917E-14 | -1.7056E-17 | 0 |
| 11 | -1 | -1.0957E-05 | -1.2423E-07 | 1.3882E-09 | -6.3136E-12 | 8.5119E-15 | 1.5168E-17 | -2.6895E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 95 | mm | 0.38 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 119 | mm | 0.476 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
