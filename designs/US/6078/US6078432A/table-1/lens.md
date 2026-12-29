# Zoom lens, 9 elements, 23.29 to 87.1 mm, f/5.7 to 9.9

- lens: US6078432A/table-1
- source: US6078432A
- example: Table 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.29 to 87.1
- f_number: 5.7 to 9.9
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 4
aspheric surfaces. The focal length is 23.29 to 87.1 mm at f/5.7 to 9.9, with a half field of 36.9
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
| 1 | 23.29 | 5.7 | 36.9 | 3 | 0.9 | 7.54 | 4.584969 |
| 2 | 87.1 | 9.9 | not given | 4.3 | 6.84 | 1.6 | 47.423921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.81 | 2.01 | 1.64974 / 33.8 | element 1 |
| 2 | -5162.409 | 0.55 | air |  |
| 3 | -32.822 | 1.07 | 1.834 / 33.5 | element 2 |
| 4 | 43.806 | 0.1 | air |  |
| 5 | 10.335 | 2.02 | 1.48749 / 70.4 | element 3 |
| 6 | 40.429 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -7.922 | 1 | 1.6388 / 59.6 | element 4 |
| 9 | -11.303 | 0.1 | air |  |
| 10 | 13.285 | 1.89 | 1.48749 / 70.4 | element 5 |
| 11 | -21.476 | 0.57 | air |  |
| 12 | 204.995 | 1 | 1.83401 / 35.7 | element 6 |
| 13 | 19.625 | 0.29 | air |  |
| 14 | 44.267 | 1.78 | 1.70043 / 37 | element 7, asphere |
| 15 | -15.55 | d15 | air | asphere |
| 16 | -7.967 | 1.4 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -11.149 | 0.27 | air | asphere |
| 18 | -9.971 | 1.3 | 1.64542 / 59.2 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.0021219 | -8.940081E-05 | -5.028311E-07 | -7.458786E-09 | -4.637929E-11 |
| 15 | -0.5020868 | 8.322891E-05 | 4.032301E-07 | 1.014452E-08 | 8.125708E-11 |
| 16 | -1.5317301 | 4.588724E-05 | 7.18906E-07 | -8.209703E-10 | -1.273897E-10 |
| 17 | 0.2835692 | -2.604726E-06 | -2.800236E-07 | -5.865696E-10 | 2.339728E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.29 | mm | 0.0932 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 87.1 | mm | 0.348 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
