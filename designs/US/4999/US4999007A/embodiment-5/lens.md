# Zoom lens, 5 elements, 8 to 16 mm, f/2 to 2.2

- lens: US4999007A/embodiment-5
- source: US4999007A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8 to 16
- f_number: 2 to 2.2
- half_field_deg: 27.5 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 5 elements
and 2 aspheric surfaces. The focal length is 8 to 16 mm at f/2 to 2.2, with a half field of 27.5 to
14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d3 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 8 | 2 | 27.5 | 44.13 | 9.86 | 2 | 6.317843 |
| 2 | 11.3 | not given | not given | 21.29 | 8.492 | 3.368 | 6.317788 |
| 3 | 16 | 2.2 | 14.5 | 6 | 6.543 | 5.316 | 6.318086 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.49216 / 57.5 | element 1, asphere |
| 2 | 19.6849 | d2 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | 17.3408 | 4.8606 | 1.7859 / 44.18 | element 2 |
| 5 | -355.5321 | 0.2 | air |  |
| 6 | 150.9988 | 3.0965 | 1.7725 / 49.66 | element 3 |
| 7 | -32.3934 | 0.8 | air |  |
| 8 | -11.1109 | 1 | 1.7847 / 26.3 | element 4 |
| 9 | 22.5539 | 0.6 | air |  |
| 10 | 37.4779 | 2.6 | 1.7725 / 49.66 | element 5 |
| 11 | -10.5961 | d11 | air | asphere |
| 12 | infinity | 10 | 1.51633 / 64.15 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 8.2892E-06 | 2.8376E-08 | -1.3982E-10 |
| 11 | 0 | 8.8431E-05 | -1.618E-07 | -4.218E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 27.5 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 11.3 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
