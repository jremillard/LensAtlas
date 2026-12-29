# Zoom lens, 14 elements, 7.5 to 50.6 mm, f/2.55 to 3.6

- lens: US6449433B2/example-1
- source: US6449433B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 50.6
- f_number: 2.55 to 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 14 elements and 2
aspheric surfaces. The focal length is 7.5 to 50.6 mm at f/2.55 to 3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.55 | not given | 1 | 24.622 | 1 | 2.381 | 2.108136 |
| 2 | 25.5 | 2.96 | not given | 28.553 | 4.49 | 7 | 2 | 2.113057 |
| 3 | 50.6 | 3.6 | not given | 40.964 | 1 | 1 | 13.578 | 2.123393 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.832 | 1.2 | 1.74 / 28.26 | element 1 |
| 2 | 46.105 | 4.909 | 1.4931 / 83.58 | element 2 |
| 3 | 557.712 | 0.1 | air |  |
| 4 | 41.139 | 3.518 | 1.4931 / 83.58 | element 3 |
| 5 | 95.433 | d5 | air |  |
| 6 | 28.766 | 0.8 | 1.8042 / 46.5 | element 4 |
| 7 | 8.145 | 6.254 | air |  |
| 8 | -24.683 | 0.8 | 1.80741 / 31.59 | element 5 |
| 9 | 408.759 | 2.972 | 1.84666 / 23.82 | element 6 |
| 10 | -15.616 | 0.727 | air |  |
| 11 | -12.222 | 0.8 | 1.5251 / 56.38 | element 7 |
| 12 | -72.536 | d12 | air | asphere |
| 13 | infinity | 0.8 | air | stop |
| 14 | 11.863 | 2.033 | 1.78831 / 47.32 | element 8 |
| 15 | 212.313 | 5.251 | air |  |
| 16 | -66.079 | 1.795 | 1.48749 / 70.44 | element 9 |
| 17 | -10.997 | 0.8 | 1.84666 / 23.82 | element 10 |
| 18 | 29.156 | 0.1 | air | asphere |
| 19 | 12.934 | 3.092 | 1.48749 / 70.44 | element 11 |
| 20 | -19.433 | 0.1 | air |  |
| 21 | -788.619 | 4.662 | 1.7985 / 22.6 | element 12 |
| 22 | -27.115 | d22 | air |  |
| 23 | 23.066 | 0.8 | 1.85 / 40.04 | element 13 |
| 24 | 11.361 | 3.5 | air |  |
| 25 | 11.74 | 1.826 | 1.7985 / 22.6 | element 14 |
| 26 | 14.538 | d26 | air |  |
| 27 | infinity | 3 | 1.5168 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -9.0791E-05 | -2.7514E-07 | -3.7035E-09 |
| 18 | 0 | 2.8853E-04 | 1.2716E-06 | 1.0778E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 25.5 | mm | 0.102 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 50.6 | mm | 0.202 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
