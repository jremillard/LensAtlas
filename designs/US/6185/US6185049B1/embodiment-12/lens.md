# Zoom lens, 4 elements, 23.2 to 65.8 mm, f/5.65 to 9.8

- lens: US6185049B1/embodiment-12
- source: US6185049B1
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 65.8
- f_number: 5.65 to 9.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 23.2 to 65.8 mm at f/5.65 to 9.8. The table gives 3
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
| 1 | 23.2 | 5.65 | not given | 2.071 | 4.1 | 8.997989 |
| 2 | 43.8 | 7.4 | not given | 4.58 | 1.536 | 24.826298 |
| 3 | 65.8 | 9.8 | not given | 5.492 | 0.5 | 41.784374 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.065 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | -27.972 | 0.1 | air |  |
| 3 | 7.315 | 3.5 | 1.51742 / 52.15 | element 2 |
| 4 | 15.617 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 90.621 | 5.5 | 1.48749 / 70.44 | element 3, asphere |
| 7 | -6.504 | d7 | air | asphere |
| 8 | -6.899 | 1.092 | 1.48749 / 70.44 | element 4, asphere |
| 9 | 20.059 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.1410562E-03 | -6.4969863E-05 | 1.1385039E-05 | -1.7948192E-06 | 8.7366773E-08 |
| 7 | 0 | 6.5012332E-04 | -8.3420723E-05 | 2.8329801E-06 | -2.744989E-08 | -1.7990462E-09 |
| 8 | 0.479 | 9.8528827E-04 | -7.8199969E-05 | 4.5004261E-06 | -1.4439033E-07 | 2.3949823E-09 |
| 9 | 0 | -5.208435E-04 | 6.3508909E-06 | -3.5839484E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 43.8 | mm | 0.175 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 65.8 | mm | 0.263 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 8, A6. The table gives 7.8199969E-05, and this file uses
  -7.8199969E-05 (another sign). Of all changes of one number it makes the picture sharpest: the
  blur on the axis is about 7 times smaller, and over the field about 17 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
