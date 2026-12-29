# Zoom lens, 11 elements, 5.1 to 48.9 mm, f/2.2 to 4.1

- lens: US6101043A/example-3
- source: US6101043A
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.9
- f_number: 2.2 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.9 mm at f/2.2 to 4.1. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.2 | not given | 0.5 | 13.505 | 9.617 | 1 | 3.478771 |
| 2 | 16 | 2.7 | not given | 9.086 | 4.919 | 5.891 | 4.726 | 3.48117 |
| 3 | 48.9 | 4.1 | not given | 13.505 | 0.5 | 0.2 | 10.417 | 3.541198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.735 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 23.658 | 3.072 | 1.59286 / 59.5 | element 2 |
| 3 | -113.204 | 0.1 | air |  |
| 4 | 16.286 | 2.151 | 1.4931 / 83.58 | element 3 |
| 5 | 52.129 | d5 | air |  |
| 6 | 32.852 | 0.65 | 1.7725 / 49.77 | element 4 |
| 7 | 7.245 | 2.565 | air |  |
| 8 | -8.386 | 0.7 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 6.514 | 1.86 | 1.84666 / 23.82 | element 6 |
| 10 | -67.944 | d10 | air | asphere |
| 11 | infinity | 0.5 | air | stop |
| 12 | 8.994 | 1.803 | 1.7049 / 53.41 | element 7, asphere |
| 13 | -757.679 | 0.6 | 1.84666 / 23.82 | element 8 |
| 14 | 16.35 | d14 | air | asphere |
| 15 | 6.901 | 2.778 | 1.48749 / 70.44 | element 9 |
| 16 | 42.197 | 0.1 | air |  |
| 17 | 7.06 | 2.808 | 1.48749 / 70.44 | element 10 |
| 18 | -25.612 | 0.1 | air |  |
| 19 | 68.296 | 2.499 | 1.84922 / 34.59 | element 11, asphere |
| 20 | 6.757 | d20 | air | asphere |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 8.7732E-04 | -1.353E-05 | 3.1574E-07 | 0 |
| 10 | 0 | 5.8793E-04 | -4.7078E-06 | -2.5169E-07 | 1.8773E-08 |
| 12 | 0 | -1.7364E-04 | 1.4615E-05 | -1.3173E-06 | 5.4342E-08 |
| 14 | 0 | -4.4606E-05 | 1.7082E-05 | -1.5023E-06 | 6.4066E-08 |
| 19 | 0 | -1.2211E-03 | 1.1329E-05 | -1.2342E-07 | 0 |
| 20 | 0 | -9.1492E-05 | 5.8137E-05 | 1.1083E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 48.9 | mm | 0.196 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
