# Zoom lens, 13 elements, 3.48 to 137.7 mm, f/1.65 to 5.13

- lens: US8254042B2/embodiment-1
- source: US8254042B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.48 to 137.7
- f_number: 1.65 to 5.13
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus". It has 13 elements and 4
aspheric surfaces. The focal length is 3.48 to 137.7 mm at f/1.65 to 5.13. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d16 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.48 | 1.65 | not given | 0.52 | 30.5 | 9.06 | 9.94 | 1.176279 |
| 2 | 35.38 | 2.24 | not given | 23.56 | 7.46 | 3.3 | 15.7 | 1.168971 |
| 3 | 137.7 | 5.13 | not given | 29.32 | 1.7 | 17.61 | 1.38 | 1.033068 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.2 | 2 | 1.492 / 58 | element 1 |
| 2 | 64.2 | 6.4 | air |  |
| 3 | 57.8 | 2 | 1.51633 / 64.1 | element 2 |
| 4 | 58.2 | 5 | air |  |
| 5 | 99.207 | 1.7 | 1.80518 / 25.4 | element 3 |
| 6 | 41.142 | 5.45 | 1.48749 / 70.2 | element 4 |
| 7 | -325.945 | 0.17 | air |  |
| 8 | 43.541 | 3.4 | 1.48749 / 70.2 | element 5 |
| 9 | 298.33 | 0.17 | air |  |
| 10 | 26.891 | 3.25 | 1.60311 / 60.6 | element 6 |
| 11 | 65.488 | d11 | air |  |
| 12 | 50.09 | 0.7 | 2.0006 / 25.5 | element 7 |
| 13 | 5.971 | 3.51 | air |  |
| 14 | -17.285 | 0.6 | 1.58313 / 59.4 | element 8 |
| 15 | 7.69 | 2.8 | 1.92286 / 18.9 | element 9 |
| 16 | 43.001 | d16 | air |  |
| 17 | infinity | 1.3 | air | stop |
| 18 | 22.573 | 2.7 | 1.58313 / 59.4 | element 10, asphere |
| 19 | 215.489 | d19 | air | asphere |
| 20 | 15.337 | 2.7 | 1.58313 / 59.4 | element 11, asphere |
| 21 | -53.052 | 0.33 | air | asphere |
| 22 | 123.556 | 0.6 | 1.84666 / 23.8 | element 12 |
| 23 | 11.628 | 3.6 | 1.51742 / 52.4 | element 13 |
| 24 | -15.274 | d24 | air |  |
| 25 | infinity | 0.3 | 1.514 / 70 |  |
| 26 | infinity | 1.51 | air |  |
| 27 | infinity | 0.8 | 1.544 / 60 |  |
| 28 | infinity | 0.6 | air |  |
| 29 | infinity | 0.75 | 1.49 / 70 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0.07355 | -8.726E-05 | 0 | 0 | 0 |
| 19 | 722.6 | -6.549E-05 | 4.12E-07 | 0 | 0 |
| 20 | -1.294 | -4.795E-05 | 1.775E-07 | 2.179E-09 | -3.479E-11 |
| 21 | -34.32 | 3.512E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.48 | mm | 0.0139 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35.38 | mm | 0.142 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 137.7 | mm | 0.551 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
