# Zoom lens, 11 elements, 5.3 to 52.97 mm, f/3.53 to 5.8

- lens: US7336426B2/example-1
- source: US7336426B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 52.97
- f_number: 3.53 to 5.8
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image pickup optical system and image
pickup apparatus". It has 11 elements and 4 aspheric surfaces. The focal length is 5.3 to 52.97 mm
at f/3.53 to 5.8, with a half field of 3 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.3 | 3.53 | 3 | 0.7 | 19.793 | 3.173 | 6.448 | 1.631 | 1.199121 |
| 2 | 16.75 | 4.42 | not given | 13.471 | 6.005 | 8.817 | 3.86 | 4.219 | 1.197717 |
| 3 | 52.97 | 5.8 | not given | 25.902 | 0.78 | 15.247 | 5.081 | 2.999 | 1.191864 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.527 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 18.111 | 0.336 | air |  |
| 3 | 18.701 | 3.584 | 1.72916 / 54.67 | element 2 |
| 4 | 164.597 | d4 | air |  |
| 5 | 22.436 | 0.7 | 1.883 / 40.8 | element 3 |
| 6 | 5.805 | 3.756 | air |  |
| 7 | -21.211 | 0.7 | 1.72916 / 54.67 | element 4 |
| 8 | 17.272 | 0.1 | air |  |
| 9 | 11.482 | 1.629 | 1.92286 / 20.88 | element 5 |
| 10 | 39.36 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 6.381 | 1.236 | 1.62004 / 36.3 | element 6 |
| 13 | 8.986 | 0.597 | air |  |
| 14 | 9.324 | 1.058 | 1.76182 / 26.61 | element 7 |
| 15 | 4.581 | 1.957 | 1.62041 / 60.34 | element 8 |
| 16 | -102.533 | 0.1 | air |  |
| 17 | 7.77 | 1 | 1.53048 / 55.72 | element 9, asphere |
| 18 | 7.928 | d18 | air | asphere |
| 19 | -46468.4 | 1 | 1.607 / 27 | element 10 |
| 20 | 12.191 | d20 | air | asphere |
| 21 | 8.054 | 2.137 | 1.53048 / 55.72 | element 11 |
| 22 | 97.265 | d22 | air | asphere |
| 23 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 4.5124761E-06 | -6.8234929E-05 | -1.0835705E-06 | -1.9800958E-07 |
| 18 | 0 | 1.0962148E-03 | -6.7970375E-05 | -1.852802E-08 | -2.8705809E-07 |
| 20 | 0 | -4.0020783E-05 | 8.120742E-06 | -8.4541484E-07 | 4.1331968E-08 |
| 22 | 0 | 2.7996326E-04 | -4.9335459E-06 | 2.8869081E-07 | -8.9376603E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 16.75 | mm | 0.067 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 52.97 | mm | 0.212 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
