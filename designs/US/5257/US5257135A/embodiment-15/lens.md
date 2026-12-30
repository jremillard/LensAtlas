# Zoom lens, 6 elements, 28.8 to 82.5 mm, f/4.6 to 5.83

- lens: US5257135A/embodiment-15
- source: US5257135A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.6 to 5.83
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 9 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.6 to 5.83. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | not given | 1 | 25.753 | 37.884216 |
| 2 | 48 | 5.2 | not given | 7.656 | 11.149 | 49.484689 |
| 3 | 82.5 | 5.83 | not given | 23.356 | 1.5 | 61.128592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 405.408 | 2 | 1.77551 / 37.9 | element 1 |
| 2 | 50.266 | 1.2 | air | asphere |
| 3 | 30.026 | 8 | 1.6425 / 58.04 | element 2, asphere |
| 4 | -715.584 | d4 | air | asphere |
| 5 | 141.354 | 1.7 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 12.667 | 5.3 | air |  |
| 7 | 28.492 | 2.9 | 1.70055 / 27.58 | element 4, asphere |
| 8 | 74.913 | d8 | air | asphere |
| 9 | infinity | 1 | air | stop |
| 10 | 15.511 | 4.8 | 1.618 / 63.39 | element 5, asphere |
| 11 | -97.241 | 5.3 | air |  |
| 12 | -50.963 | 5.6 | 1.84666 / 23.83 | element 6, asphere |
| 13 | 448.797 | d13 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.4308E-08 | -7.844E-09 | -2.0536E-12 | 0 |
| 3 | 0 | -1.664E-06 | -8.8888E-09 | 3.0593E-11 | 0 |
| 4 | 0 | 9.0826E-07 | 1.1064E-08 | 1.7615E-11 | 0 |
| 5 | 0 | 1.5776E-05 | -1.2957E-07 | 2.4863E-10 | 0 |
| 7 | 0 | -4.3133E-05 | 1.3659E-07 | 1.0589E-09 | -7.7077E-12 |
| 8 | 0 | -6.0242E-05 | 1.0352E-07 | -1.1022E-09 | -2.6664E-12 |
| 10 | 0 | -1.1383E-05 | 5.8691E-08 | -2.9413E-09 | 2.5035E-11 |
| 12 | 0 | 3.8401E-05 | -5.6513E-08 | -1.5405E-09 | 0 |
| 13 | 0 | 1.0034E-04 | 2.5007E-07 | 2.614E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 7, A10. The table of this example prints 7.7077E-12. The patent prints
  the same digits in another place as -7.7077E-12. With that the blur on the axis is 1.4 times
  smaller, and over the field 2.3 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
