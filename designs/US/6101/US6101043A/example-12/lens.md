# Zoom lens, 11 elements, 5.1 to 48.7 mm, f/2.81 to 4.1

- lens: US6101043A/example-12
- source: US6101043A
- example: Example 12, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.7
- f_number: 2.81 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.7 mm at f/2.81 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.81 | not given | 0.5 | 12.417 | 5.685 | 1.15 | 2.366578 |
| 2 | 16 | 3.62 | not given | 13.356 | 5.161 | 1.809 | 5.026 | 2.366761 |
| 3 | 48.7 | 4.1 | not given | 23.059 | 0.5 | 0.2 | 6.635 | 2.393105 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.573 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 24.414 | 2.746 | 1.4931 / 83.58 | element 2 |
| 3 | -381.263 | 0.1 | air |  |
| 4 | 22.675 | 1.904 | 1.48749 / 70.44 | element 3 |
| 5 | 55.836 | d5 | air |  |
| 6 | 75.409 | 0.7 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 7.577 | 4.153 | air | asphere |
| 8 | -8.104 | 0.6 | 1.7725 / 49.77 | element 5 |
| 9 | 11.284 | 1.17 | 1.84666 / 23.82 | element 6 |
| 10 | -27.352 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 5.838 | 1.882 | 1.60021 / 58.99 | element 7, asphere |
| 13 | -368.366 | 0.1 | air | asphere |
| 14 | 8.835 | 0.5 | 1.84666 / 23.82 | element 8 |
| 15 | 5.247 | d15 | air |  |
| 16 | 5.021 | 2.899 | 1.48749 / 70.44 | element 9 |
| 17 | -19.996 | 0.1 | air |  |
| 18 | 7.465 | 0.72 | 1.8453 / 40.44 | element 10, asphere |
| 19 | 3.677 | 0.5 | air | asphere |
| 20 | 4.985 | 2.292 | 1.48749 / 70.44 | element 11 |
| 21 | 6.356 | d21 | air |  |
| 22 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.3469E-04 | 3.9659E-06 | -8.5661E-08 | 0 |
| 7 | 0 | 2.8413E-04 | 1.569E-05 | 5.6334E-07 | 0 |
| 12 | 0 | -6.4367E-04 | -2.069E-05 | 9.6767E-08 | -1.7214E-07 |
| 13 | 0 | -2.8758E-04 | -7.2834E-06 | -1.1256E-06 | -1.0975E-07 |
| 18 | 0 | -4.7552E-03 | 1.8708E-04 | -1.0431E-05 | 2.4544E-07 |
| 19 | 0 | -5.3185E-03 | 2.1778E-04 | -1.3316E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
