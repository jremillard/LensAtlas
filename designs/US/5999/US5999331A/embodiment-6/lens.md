# Zoom lens, 4 elements, 25.6 to 72.9 mm, f/5.84 to 10.01

- lens: US5999331A/embodiment-6
- source: US5999331A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.6 to 72.9
- f_number: 5.84 to 10.01
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 25.6 to 72.9 mm at f/5.84 to 10.01. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 25.6 | 5.84 | not given | 11.54 | 5.49046 |
| 2 | 40 | 7.41 | not given | 6.225 | 19.050259 |
| 3 | 72.9 | 10.01 | not given | 1.96 | 50.036334 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.109 | 1.7 | 1.84506 / 23.66 | element 1, asphere |
| 2 | -24.144 | 3.2 | air | asphere |
| 3 | 198.91 | 2.93 | 1.48749 / 70.44 | element 2 |
| 4 | -8.981 | 1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -54.426 | 2.7 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -19.497 | 3.05 | air | asphere |
| 8 | -9.116 | 0.8 | 1.8061 / 40.73 | element 4 |
| 9 | -66.494 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.3978E-04 | 6.8411E-06 | 1.0693E-08 | -9.1714E-10 | -4.9494E-11 | -1.1339E-12 |
| 2 | 0 | 9.5216E-05 | 5.1358E-06 | 4.6181E-07 | -2.3276E-08 | 4.5202E-10 | -1.1339E-12 |
| 6 | 0 | 8.9456E-05 | -1.0848E-06 | 3.5978E-07 | -1.3663E-08 | 2.12E-10 | -1.1339E-12 |
| 7 | 0 | -1.4647E-05 | 7.6009E-07 | 5.0691E-08 | 7.8688E-12 | -4.3403E-11 | 5.5865E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.6 | mm | 0.102 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 72.9 | mm | 0.292 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
