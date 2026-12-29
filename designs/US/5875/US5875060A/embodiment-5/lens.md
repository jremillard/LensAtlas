# Zoom lens, 5 elements, 95 to 150 mm, f/8.8 to 13.89

- lens: US5875060A/embodiment-5
- source: US5875060A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 95 to 150
- f_number: 8.8 to 13.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 95 to 150 mm at f/8.8 to 13.89. The table gives 3 positions.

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
| 1 | 95 | 8.8 | not given | 9.117 | 105.588086 |
| 2 | 119 | 11.02 | not given | 4.927 | 126.482956 |
| 3 | 150 | 13.89 | not given | 1.5 | 153.468182 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -79.016 | 1.034 | 1.58913 / 61.11 | element 1 |
| 2 | 19.576 | 3.505 | air |  |
| 3 | 23.7 | 3.963 | 1.5251 / 56.38 | element 2 |
| 4 | 72.286 | 3.5 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 59.036 | 6.089 | 1.48749 / 70.44 | element 3 |
| 7 | -42.994 | 0.152 | air |  |
| 8 | 40.804 | 8.089 | 1.5168 / 64.2 | element 4 |
| 9 | -620.243 | 5.364 | air |  |
| 10 | 53.789 | 2.905 | 1.5834 / 30.23 | element 5, asphere |
| 11 | 21.906 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 10 | 0 | -2.1201E-05 | -1.4938E-07 | 1.6926E-09 | -9.3664E-12 | 2.2122E-14 | -1.5424E-17 | 0 |
| 11 | -1 | -1.0965E-05 | -1.2427E-07 | 1.3872E-09 | -6.3245E-12 | 7.9407E-15 | 1.0563E-17 | -6.8916E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 95 | mm | 0.38 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 119 | mm | 0.476 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 150 | mm | 0.6 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
