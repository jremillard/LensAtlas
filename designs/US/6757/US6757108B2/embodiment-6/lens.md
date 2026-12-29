# Zoom lens, 11 elements, 29 to 87 mm, f/3.5 to 5.9

- lens: US6757108B2/embodiment-6
- source: US6757108B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 87
- f_number: 3.5 to 5.9
- half_field_deg: 38.2 to 13.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 29 to 87 mm at f/3.5 to 5.9, with a half field of 38.2 to 13.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.5 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.5 | 38.2 | 34.92 | 4.57 | 8.01 | 36.7124 |
| 2 | 52.89 | 4.5 | 22 | 11.67 | 7.59 | 4.99 | 52.94512 |
| 3 | 87 | 5.9 | 13.7 | 1.35 | 11.24 | 1.34 | 73.73489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.274 | 1.2 | 1.60311 / 60.7 | element 1 |
| 2 | 20.174 | 8.86 | air |  |
| 3 | 128.303 | 1.5 | 1.6779 / 55.3 | element 2 |
| 4 | 38.046 | 0.7 | air |  |
| 5 | 35.956 | 3.5 | 1.84666 / 23.8 | element 3 |
| 6 | 69.757 | 0.2 | air |  |
| 7 | 60.695 | 2 | 1.52538 / 56.3 | element 4 |
| 8 | 44.562 | d8 | air | asphere |
| 9 | 25.001 | 4.46 | 1.58913 / 61.2 | element 5 |
| 10 | -55.016 | 0.1 | air |  |
| 11 | 31.21 | 4.65 | 1.51742 / 52.4 | element 6 |
| 12 | -27.089 | 1 | 1.80518 / 25.4 | element 7 |
| 13 | 167.329 | d13 | air |  |
| 14 | -81.962 | 4.48 | 1.80518 / 25.4 | element 8 |
| 15 | -14 | 1 | 1.8061 / 40.9 | element 9 |
| 16 | 41.231 | d16 | air |  |
| 17 | -4585.308 | 3.37 | 1.7725 / 49.6 | element 10 |
| 18 | -20.293 | 1.15 | air |  |
| 19 | -15.095 | 1 | 1.80518 / 25.4 | element 11 |
| 20 | -24.749 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -5.855E-06 | -2.0789E-09 | -2.7939E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 52.89 | mm | 0.212 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 36.7 | mm | 0.147 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.9 | mm | 0.212 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.7 | mm | 0.295 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
