# Zoom lens, 5 elements, 23.2 to 65.8 mm, f/5.65 to 9.68

- lens: US6185049B1/embodiment-5
- source: US6185049B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 65.8
- f_number: 5.65 to 9.68
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 23.2 to 65.8 mm at f/5.65 to 9.68. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 23.2 | 5.65 | not given | 1.3 | 8.43 | 5.106849 |
| 2 | 43.8 | 7.4 | not given | 6.46 | 3.36 | 19.237769 |
| 3 | 65.8 | 9.68 | not given | 9.88 | 0.87 | 32.543927 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.259 | 0.9 | 1.846737 / 24.05 | element 1 |
| 2 | -35.817 | 0.1 | air |  |
| 3 | 13.658 | 1.97 | 1.52513 / 65.58 | element 2 |
| 4 | -203.849 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | -7.91 | 1.05 | 1.48749 / 70.44 | element 3 |
| 7 | -8.799 | 1.56 | air |  |
| 8 | 97.145 | 5 | 1.48749 / 70.44 | element 4, asphere |
| 9 | -11.514 | d9 | air | asphere |
| 10 | -9.038 | 2.5 | 1.498923 / 68.81 | element 5, asphere |
| 11 | 33.85 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -3.07057E-05 | -1.40534E-05 | 1.46019E-06 | -6.66143E-08 | 1.84667E-09 |
| 9 | 0 | 2.3606E-04 | -1.34259E-05 | 7.57991E-08 | 1.9542E-08 | -3.846E-10 |
| 10 | 0.3312 | 2.24838E-04 | -1.79684E-05 | 8.77182E-07 | -2.09518E-08 | 1.99513E-10 |
| 11 | 0 | -1.76321E-04 | 1.23555E-06 | -6.47524E-09 | 7.73139E-12 | 5.57564E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 43.8 | mm | 0.175 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 65.8 | mm | 0.263 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
