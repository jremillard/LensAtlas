# Zoom lens, 7 elements, 7.2 to 20.6 mm, f/3.9 to 5.77

- lens: US6025961A/embodiment-11
- source: US6025961A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.6
- f_number: 3.9 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 7
elements and 2 aspheric surfaces. The focal length is 7.2 to 20.6 mm at f/3.9 to 5.77. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.9 | not given | 23.556 | 3 | 8.623945 |
| 2 | 12.2 | 4.59 | not given | 10.051 | 8.049 | 8.623496 |
| 3 | 20.6 | 5.77 | not given | 2.056 | 16.575 | 8.623096 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.925 | 1 | 1.781 / 44.55 | element 1 |
| 2 | 8.252 | 3.36 | air |  |
| 3 | 24.43 | 1 | 1.7725 / 49.77 | element 2 |
| 4 | 8.084 | 1.96 | air |  |
| 5 | 17.271 | 2.59 | 1.84506 / 23.66 | element 3, asphere |
| 6 | 49.411 | d6 | air | asphere |
| 7 | infinity | 1.5 | air | stop |
| 8 | 21.471 | 2 | 1.51823 / 58.96 | element 4 |
| 9 | -28.121 | 0.2 | air |  |
| 10 | 8.645 | 1.98 | 1.744 / 44.9 | element 5 |
| 11 | 24.15 | 1.26 | air |  |
| 12 | -62.29 | 2.86 | 1.84666 / 23.83 | element 6 |
| 13 | 7.081 | 1.75 | air |  |
| 14 | 15.05 | 2.44 | 1.58144 / 40.89 | element 7 |
| 15 | -12.512 | d15 | air |  |
| 16 | infinity | 4 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -4.9472E-05 | -9.0109E-06 | 6.5226E-07 | -1.4834E-08 | 5.6213E-11 |
| 6 | 0 | -2.0585E-04 | -1.3606E-05 | 1.0689E-06 | -3.4439E-08 | 3.4185E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 12.2 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 20.6 | mm | 0.0824 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
