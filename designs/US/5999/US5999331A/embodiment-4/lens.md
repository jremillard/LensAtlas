# Zoom lens, 4 elements, 25.6 to 72.8 mm, f/5.85 to 10.02

- lens: US5999331A/embodiment-4
- source: US5999331A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.6 to 72.8
- f_number: 5.85 to 10.02
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 25.6 to 72.8 mm at f/5.85 to 10.02. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 25.6 | 5.85 | not given | 12.011 | 5.155864 |
| 2 | 40 | 6.5 | not given | 6.428 | 18.784554 |
| 3 | 72.8 | 10.02 | not given | 1.961 | 49.77498 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.025 | 2.041 | 1.84506 / 23.66 | element 1, asphere |
| 2 | -24.258 | 4.5 | air | asphere |
| 3 | 41.778 | 3 | 1.48749 / 70.44 | element 2 |
| 4 | -11.134 | 1.1 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -49.804 | 3.35 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -15.556 | 2.8 | air | asphere |
| 8 | -8.615 | 0.8 | 1.7725 / 49.62 | element 4 |
| 9 | -75.03 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -11.763 | -3.0885E-04 | 1.0508E-05 | -2.5631E-07 | 7.8216E-09 | -1.1942E-10 | -4.421E-15 |
| 2 | -0.80897 | 1.2722E-04 | 3.6466E-06 | 1.4841E-09 | 3.3726E-09 | -8.9996E-11 | -4.421E-15 |
| 6 | 38.444 | 1.1423E-04 | -3.3689E-06 | 1.8268E-07 | -3.6235E-09 | 2.2505E-11 | -4.421E-15 |
| 7 | 1.406 | -2.1402E-05 | 1.9459E-06 | -1.5108E-07 | 3.3206E-09 | -2.6933E-11 | -9.4394E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.6 | mm | 0.102 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 72.8 | mm | 0.291 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
