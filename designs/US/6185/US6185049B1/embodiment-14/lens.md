# Zoom lens, 4 elements, 23.2 to 87.75 mm, f/5.65 to 10.75

- lens: US6185049B1/embodiment-14
- source: US6185049B1
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 87.75
- f_number: 5.65 to 10.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 23.2 to 87.75 mm at f/5.65 to 10.75. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 23.2 | 5.65 | not given | 2.846 | 8.555 | 6.995379 |
| 2 | 65.8 | 9.68 | not given | 10.634 | 1.684 | 36.879574 |
| 3 | 87.75 | 10.75 | not given | 11.617 | 0.547 | 52.40648 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.382 | 0.8 | 1.80518 / 25.43 | element 1 |
| 2 | -64.462 | 0.1 | air |  |
| 3 | 11.767 | 2.5 | 1.48749 / 70.44 | element 2 |
| 4 | 98.066 | d4 | air |  |
| 5 | infinity | 1.116 | air | stop |
| 6 | -12.92 | 5 | 1.48749 / 70.44 | element 3, asphere |
| 7 | -5.954 | d7 | air | asphere |
| 8 | -12.374 | 0.9 | 1.5168 / 64.2 | element 4, asphere |
| 9 | 19.084 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.0529281E-03 | -2.3799957E-05 | -3.2454137E-06 | 7.0068618E-07 | -5.0290059E-08 |
| 7 | 0 | 2.7910296E-04 | -3.3723934E-05 | 3.2875243E-06 | -1.5975363E-07 | 3.1600858E-09 |
| 8 | -11.1025 | -1.1100734E-03 | 7.674259E-06 | 3.7649214E-07 | -9.6705926E-09 | 7.042777E-11 |
| 9 | 0 | -6.9009201E-04 | 1.0826764E-05 | -9.3447054E-08 | 3.611333E-10 | -3.2082971E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 65.8 | mm | 0.263 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 87.75 | mm | 0.351 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
