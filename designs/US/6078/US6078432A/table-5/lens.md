# Zoom lens, 9 elements, 23.31 to 87.13 mm, f/5.7 to 9.9

- lens: US6078432A/table-5
- source: US6078432A
- example: Table 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.31 to 87.13
- f_number: 5.7 to 9.9
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 4
aspheric surfaces. The focal length is 23.31 to 87.13 mm at f/5.7 to 9.9, with a half field of 36.9
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 23.31 | 5.7 | 36.9 | 3 | 0.6 | 6.79 | 4.548954 |
| 2 | 87.13 | 9.9 | not given | 5.11 | 5.79 | 1.6 | 44.98444 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.671 | 1.79 | 1.5804 / 40 | element 1 |
| 2 | 140.573 | 2.01 | air |  |
| 3 | -28.011 | 2.5 | 1.834 / 35.8 | element 2 |
| 4 | 156.857 | 0.1 | air |  |
| 5 | 11.877 | 1.61 | 1.48749 / 70.4 | element 3 |
| 6 | 61.968 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -17 | 1 | 1.77706 / 50.3 | element 4 |
| 9 | -31.981 | 0.1 | air |  |
| 10 | 12.16 | 2.22 | 1.48749 / 70.4 | element 5 |
| 11 | -104.818 | 2.15 | air |  |
| 12 | 81.123 | 1 | 1.834 / 23.5 | element 6 |
| 13 | 30.593 | 0.1 | air |  |
| 14 | 31.79 | 1.96 | 1.68873 / 34.5 | element 7, asphere |
| 15 | -17.93 | d15 | air | asphere |
| 16 | -7.407 | 1.4 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -10.9 | 0.1 | air | asphere |
| 18 | -10.012 | 1.3 | 1.69835 / 56.6 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.0057223 | -1.014581E-04 | -5.429798E-07 | -7.740082E-09 | -5.647785E-11 |
| 15 | -0.5370596 | 8.848573E-05 | 3.86585E-07 | 9.685035E-09 | 8.249286E-11 |
| 16 | -1.4767531 | 4.340429E-05 | 7.198304E-07 | 7.560969E-10 | -8.295763E-11 |
| 17 | 0.3994311 | 1.125468E-06 | -1.619141E-07 | -1.839899E-10 | 1.957988E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.31 | mm | 0.0932 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 87.13 | mm | 0.349 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
