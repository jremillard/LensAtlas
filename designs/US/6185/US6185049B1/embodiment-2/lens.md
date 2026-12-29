# Zoom lens, 5 elements, 23.2 to 65.8 mm, f/5.65 to 9.68

- lens: US6185049B1/embodiment-2
- source: US6185049B1
- example: Embodiment 2, in text.md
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
| 1 | 23.2 | 5.65 | not given | 1.3 | 6.11 | 9.092783 |
| 2 | 43.8 | 7.4 | not given | 5.28 | 2.73 | 24.093446 |
| 3 | 65.8 | 9.68 | not given | 7.5 | 1.16 | 39.047981 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.487 | 0.9 | 1.789039 / 28.29 | element 1 |
| 2 | -64.858 | 0.1 | air |  |
| 3 | 13.264 | 2.19 | 1.54937 / 63.09 | element 2 |
| 4 | -67.322 | d4 | air |  |
| 5 | infinity | 0.3 | air | stop |
| 6 | -11.233 | 2.35 | 1.48749 / 70.44 | element 3 |
| 7 | -22.177 | 1.7 | air |  |
| 8 | 109.718 | 3.35 | 1.48749 / 70.44 | element 4, asphere |
| 9 | -6.982 | d9 | air | asphere |
| 10 | -8.35 | 1 | 1.490959 / 69.93 | element 5, asphere |
| 11 | 20.059 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -6.10573E-04 | -1.62954E-05 | 9.31807E-07 | -1.93524E-07 | 5.70399E-09 |
| 9 | 0 | 1.85627E-04 | -1.3566E-05 | -4.6436E-07 | 1.25505E-08 | -7.65374E-10 |
| 10 | 0.4022 | 3.05796E-04 | -1.603E-05 | 7.67961E-07 | -2.06933E-08 | 2.98322E-10 |
| 11 | 0 | -3.35945E-04 | 2.68683E-06 | -8.29663E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 43.8 | mm | 0.175 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 65.8 | mm | 0.263 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
