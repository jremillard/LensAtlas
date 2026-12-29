# Zoom lens, 5 elements, 20.6 to 48.8 mm, f/5.82 to 8.4

- lens: US5999331A/embodiment-1
- source: US5999331A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 48.8
- f_number: 5.82 to 8.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 20.6 to 48.8 mm at f/5.82 to 8.4. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 20.6 | 5.82 | not given | 8.676 | 4.82922 |
| 2 | 31.6 | 6.2 | not given | 3.988 | 16.612975 |
| 3 | 48.8 | 8.4 | not given | 0.9 | 34.976837 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.284 | 1.5 | 1.84506 / 23.66 | element 1, asphere |
| 2 | -20.286 | 1.3 | air | asphere |
| 3 | infinity | 1.3 | air | stop |
| 4 | -9.843 | 1 | 1.80518 / 25.43 | element 2 |
| 5 | -11.404 | 0.1 | air |  |
| 6 | 460.653 | 2.6 | 1.48749 / 70.44 | element 3 |
| 7 | -7.196 | d7 | air |  |
| 8 | -43.708 | 2.781 | 1.5251 / 56.38 | element 4, asphere |
| 9 | -19.589 | 3.682 | air | asphere |
| 10 | -7.966 | 0.8 | 1.757 / 47.71 | element 5 |
| 11 | -41.249 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.4162E-04 | 5.6114E-05 | -7.5287E-06 | 6.5612E-07 | -2.1864E-08 | 0 |
| 2 | 0 | 8.3236E-04 | 2.087E-05 | -7.4283E-08 | 1.3988E-07 | -6.2795E-09 | 0 |
| 8 | 0 | 1.9503E-04 | -1.3875E-05 | 1.2823E-06 | -4.5437E-08 | 7.3124E-10 | -4.2684E-12 |
| 9 | 0 | 3.0932E-05 | -6.9574E-06 | 4.3539E-07 | -7.4512E-09 | -1.5843E-11 | 9.8606E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 31.6 | mm | 0.126 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
