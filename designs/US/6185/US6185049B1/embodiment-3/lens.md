# Zoom lens, 5 elements, 23.2 to 87.8 mm, f/5.65 to 10.75

- lens: US6185049B1/embodiment-3
- source: US6185049B1
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 87.8
- f_number: 5.65 to 10.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 23.2 to 87.8 mm at f/5.65 to 10.75. The table gives 3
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
| 1 | 23.2 | 5.65 | not given | 1.3 | 5.6 | 8.997878 |
| 2 | 43.8 | 7.6 | not given | 4.8 | 2.48 | 25.375944 |
| 3 | 87.8 | 10.75 | not given | 7.23 | 0.5 | 59.635637 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.976 | 1.16 | 1.849316 / 35.15 | element 1 |
| 2 | -155.784 | 0.1 | air |  |
| 3 | 9.539 | 2.68 | 1.48749 / 70.44 | element 2 |
| 4 | 87.292 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | 17.653 | 1 | 1.48749 / 70.44 | element 3 |
| 7 | -501.503 | 1.37 | air |  |
| 8 | -7.909 | 4 | 1.489733 / 70.11 | element 4, asphere |
| 9 | -5.099 | d9 | air | asphere |
| 10 | -7.372 | 1 | 1.48862 / 70.27 | element 5, asphere |
| 11 | 28.204 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.00105E-03 | -8.20597E-06 | -8.87075E-07 | 0 | 0 |
| 9 | 0 | 6.81194E-04 | 5.76885E-08 | 1.21103E-06 | -5.22516E-08 | 2.55387E-09 |
| 10 | -0.5964 | -8.8075E-08 | -1.03748E-05 | 7.21087E-07 | -2.04853E-08 | 1.63552E-10 |
| 11 | 0 | -4.9266E-04 | 8.10285E-06 | -9.08402E-08 | 3.98813E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 43.8 | mm | 0.175 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 87.8 | mm | 0.351 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
