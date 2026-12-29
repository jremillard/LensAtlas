# Zoom lens, 9 elements, 23.26 to 86.84 mm, f/5.7 to 9.9

- lens: US6078432A/table-3
- source: US6078432A
- example: Table 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.26 to 86.84
- f_number: 5.7 to 9.9
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 4
aspheric surfaces. The focal length is 23.26 to 86.84 mm at f/5.7 to 9.9, with a half field of 36.9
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
| 1 | 23.26 | 5.7 | 36.9 | 3 | 1.3 | 7.11 | 4.24915 |
| 2 | 86.84 | 9.9 | not given | 4.61 | 6.81 | 1.6 | 45.19878 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.548 | 1.88 | 1.66845 / 36.6 | element 1 |
| 2 | -141.093 | 0.35 | air |  |
| 3 | -35.239 | 1.01 | 1.83421 / 37.1 | element 2 |
| 4 | 14.711 | 0.1 | air |  |
| 5 | 9.023 | 1.93 | 1.48749 / 70.4 | element 3 |
| 6 | 50.499 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -5.497 | 1 | 1.49762 / 65.1 | element 4 |
| 9 | -6.683 | 0.12 | air |  |
| 10 | 12.552 | 2.25 | 1.48749 / 70.4 | element 5 |
| 11 | -13.107 | 0.1 | air |  |
| 12 | -48.136 | 1.01 | 1.83427 / 39.4 | element 6 |
| 13 | 25.917 | 0.23 | air |  |
| 14 | 45.855 | 1.69 | 1.6653 / 32.6 | element 7, asphere |
| 15 | -19.115 | d15 | air | asphere |
| 16 | -8.553 | 1.4 | 1.49023 / 57.5 | element 8, asphere |
| 17 | -11.946 | 0.64 | air | asphere |
| 18 | -9.622 | 1.3 | 1.67853 / 57.6 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.007363 | -1.145335E-04 | -6.579069E-07 | -8.636244E-09 | -5.264167E-11 |
| 15 | -0.6391096 | 1.014806E-04 | 5.977515E-07 | 1.170074E-08 | 8.86074E-11 |
| 16 | -1.9675773 | 5.422718E-05 | 7.209337E-07 | -1.660916E-09 | -1.584739E-10 |
| 17 | 0.3265417 | -4.460307E-06 | -4.084715E-07 | -2.025643E-09 | 3.211308E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.26 | mm | 0.093 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 86.84 | mm | 0.347 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
