# Zoom lens, 12 elements, 102.5 to 291.7 mm, f/4.6 to 5.8

- lens: US5973836A/embodiment-1
- source: US5973836A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 102.5 to 291.7
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system having an optical system shake
compensating function". It has 12 elements and 2 aspheric surfaces. The focal length is 102.5 to
291.7 mm at f/4.6 to 5.8. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 102.5 | 4.6 | not given | 4.021 | 30.59 | 25.014 | 36.899779 |
| 2 | 291.7 | 5.8 | not given | 56.158 | 1.971 | 0.992 | 86.333583 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.908 | 2 | 1.6815 / 36.64 | element 1 |
| 2 | 70.684 | 0.1 | air |  |
| 3 | 70.684 | 7.8 | 1.4931 / 83.58 | element 2 |
| 4 | -373.18 | 0.2 | air |  |
| 5 | 63.681 | 4.98 | 1.4931 / 83.58 | element 3 |
| 6 | 331.659 | d6 | air |  |
| 7 | -56.449 | 2.317 | 1.71736 / 29.42 | element 4 |
| 8 | -33.333 | 1 | 1.713 / 53.93 | element 5 |
| 9 | 44.535 | 2.95 | air | asphere |
| 10 | 53.342 | 3 | 1.762 / 40.36 | element 6, asphere |
| 11 | -238.454 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | 84.751 | 1.7 | 1.84666 / 23.82 | element 7 |
| 14 | 32.181 | 3.06 | air |  |
| 15 | 56.838 | 3.6 | 1.5168 / 64.2 | element 8 |
| 16 | -115.075 | 0.5 | air |  |
| 17 | 39.665 | 4.8 | 1.5168 / 64.2 | element 9 |
| 18 | -51.703 | d18 | air |  |
| 19 | 479.917 | 1.7 | 1.7545 / 51.57 | element 10 |
| 20 | 30.939 | 1.95 | air |  |
| 21 | -295.373 | 3.6 | 1.67339 / 29.25 | element 11 |
| 22 | -22.081 | 1.7 | 1.7545 / 51.57 | element 12 |
| 23 | -2291.843 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | -4.4877E-06 | -9.2231E-09 |
| 10 | 0 | -2.8259E-06 | -7.5299E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 102.5 | mm | 0.41 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 291.7 | mm | 1.17 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
