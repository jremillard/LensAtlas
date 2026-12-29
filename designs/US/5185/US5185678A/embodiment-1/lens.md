# Zoom lens, 18 elements, 28.8 to 195 mm, f/4.1 to 5.8

- lens: US5185678A/embodiment-1
- source: US5185678A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 195
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact high ratio zoom lens
system". It has 18 elements and one aspheric surface. The focal length is 28.8 to 195 mm at f/4.1 to
5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d23 | d32 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | not given | 0.6 | 19.65 | 4.8 | 1.5 | 40.38894 |
| 2 | 80 | 5.5 | not given | 23.788 | 9.411 | 1.3 | 5 | 54.625684 |
| 3 | 195 | 5.8 | not given | 38.538 | 0.8 | 0.8 | 5.5 | 64.241389 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.009 | 2 | 1.84666 / 23.82 | element 1 |
| 2 | 63 | 9 | 1.67 / 57.07 | element 2 |
| 3 | -421.628 | 0.15 | air |  |
| 4 | 42.081 | 5.8 | 1.618 / 63.39 | element 3 |
| 5 | 92.583 | d5 | air |  |
| 6 | 83.645 | 1.2 | 1.85 / 40.04 | element 4 |
| 7 | 15 | 5.2 | air |  |
| 8 | -243.241 | 2.5 | 1.7985 / 22.6 | element 5 |
| 9 | -36.067 | 1.1 | 1.7725 / 49.77 | element 6 |
| 10 | 27.207 | 0.2 | air |  |
| 11 | 21.566 | 3 | 1.75 / 25.14 | element 7 |
| 12 | 7429.417 | 1.3 | air |  |
| 13 | -24.041 | 1.1 | 1.7545 / 51.57 | element 8 |
| 14 | -85.519 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 24.641 | 3 | 1.51728 / 69.68 | element 9 |
| 17 | -105.581 | 0.12 | air |  |
| 18 | 39.937 | 2 | 1.5168 / 64.2 | element 10 |
| 19 | 239.384 | 0.12 | air |  |
| 20 | 40.841 | 2.5 | 1.51823 / 58.96 | element 11 |
| 21 | 197.755 | 1.2 | air |  |
| 22 | -36.971 | 1.2 | 1.84666 / 23.82 | element 12 |
| 23 | -296.208 | d23 | air |  |
| 24 | 62.284 | 2 | 1.59551 / 39.22 | element 13 |
| 25 | -214.492 | 0.2 | air |  |
| 26 | 74.062 | 2 | 1.5168 / 64.2 | element 14 |
| 27 | -50.848 | 3 | air |  |
| 28 | -305.73 | 0.035 | 1.5179 / 52.31 | element 15, asphere |
| 29 | -305.73 | 1.2 | 1.834 / 37.05 | element 16 |
| 30 | 21.472 | 1 | air |  |
| 31 | 27.892 | 3 | 1.54072 / 47.2 | element 17 |
| 32 | -44.997 | d32 | air |  |
| 33 | -26.77 | 1.5 | 1.58913 / 61.11 | element 18 |
| 34 | -63.747 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 28 | 0 | -4.2582E-05 | -4.9696E-08 | -7.7675E-10 | 4.4972E-12 | -3.2668E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 80 | mm | 0.32 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
