# Zoom lens, 5 elements, 6.2 to 17.5 mm, f/4.1 to 5.8

- lens: US5999324A/embodiment-4
- source: US5999324A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 17.5
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system for focusing an object up on an
image surface of a solid-state image device". It has 5 elements and 4 aspheric surfaces. The focal
length is 6.2 to 17.5 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.2 | 4.1 | not given | 27.096 | 3 | 1.090839 |
| 2 | 9.7 | 4.9 | not given | 12.747 | 5.253 | 1.091558 |
| 3 | 17.5 | 5.8 | not given | 1.667 | 10.203 | 1.094017 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.392 | 1 | 1.61293 / 36.96 | element 1 |
| 2 | 6.877 | 3 | air |  |
| 3 | 29.403 | 2.4 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 208.263 | d4 | air | asphere |
| 5 | infinity | 1.8 | air | stop |
| 6 | 4.249 | 2.9 | 1.618 / 63.39 | element 3 |
| 7 | 50.171 | 1.5 | air |  |
| 8 | -4.854 | 1 | 1.84666 / 23.82 | element 4, asphere |
| 9 | -11.465 | d9 | air | asphere |
| 10 | infinity | 4.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.5 | air |  |
| 12 | infinity | 1.2 | 1.58913 / 61.11 | element 5 |
| 13 | -14.286 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.9608E-05 | 2.188E-06 | -8.0228E-09 | -7.6205E-10 | 4.3686E-12 |
| 4 | 0 | -1.5833E-04 | -6.5843E-07 | 1.9636E-08 | -1.7223E-09 | -9.022E-12 |
| 8 | 0 | 4.0439E-03 | 4.7048E-05 | 1.3896E-06 | 8.5541E-10 | 6.5927E-12 |
| 9 | 0 | 5.6004E-03 | 2.7703E-04 | 3.855E-06 | 1.5857E-09 | 6.7739E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 9.7 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
