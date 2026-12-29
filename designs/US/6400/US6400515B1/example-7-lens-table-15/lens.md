# Zoom lens, 11 elements, 6.7 to 25.9 mm

- lens: US6400515B1/example-7-lens-table-15
- source: US6400515B1
- example: Example 7 lens table 15, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 25.9
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 11 elements and 4 aspheric
surfaces. The focal length is 6.7 to 25.9 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.7 | not given | not given | 0.7 | 8.116 | 4.156 | 2.202 | 2.312851 |
| 2 | 16.5 | not given | not given | 6.093 | 2.723 | 1.252 | 5.106 | 2.318936 |
| 3 | 25.9 | not given | not given | 8.316 | 0.5 | 0.2 | 6.158 | 2.320113 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.797 | 1.1 | 1.8335 / 21 | element 1 |
| 2 | 23.685 | 3.04 | 1.7545 / 51.57 | element 2 |
| 3 | -295.13 | 0.1 | air |  |
| 4 | 14.636 | 2.088 | 1.7545 / 51.57 | element 3 |
| 5 | 36.561 | d5 | air |  |
| 6 | 331.726 | 1.2 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 6.964 | 3.281 | air | asphere |
| 8 | -7.055 | 0.7 | 1.7725 / 49.77 | element 5 |
| 9 | 17.529 | 1.305 | 1.8335 / 21 | element 6 |
| 10 | -20.01 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 17.211 | 1.748 | 1.64939 / 40.02 | element 7 |
| 13 | -8.162 | 0.5 | 1.84666 / 23.82 | element 8 |
| 14 | -26.221 | d14 | air |  |
| 15 | 6.566 | 2.884 | 1.59898 / 59.07 | element 9 |
| 16 | -51.162 | 1.371 | air |  |
| 17 | 56.257 | 1.2 | 1.84666 / 23.82 | element 10, asphere |
| 18 | 8.477 | 2.119 | air | asphere |
| 19 | 11.481 | 1.866 | 1.48749 / 70.44 | element 11 |
| 20 | -130.207 | d20 | air |  |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.9 | 5.3164E-04 | -4.8611E-06 | 3.858E-08 |
| 7 | -0.9 | 5.2331E-04 | 1.0727E-05 | 1.0211E-06 |
| 17 | -0.9 | 0 | -2.2893E-05 | 3.1631E-07 |
| 18 | -0.9 | 8.1168E-04 | -6.6566E-06 | 1.7258E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | lens table of Example 7 lens table 15 in text.md |
| f_2 | focal length | position 2 | 16.5 | mm | 0.066 | printed | lens table of Example 7 lens table 15 in text.md |
| f_3 | focal length | position 3 | 25.9 | mm | 0.104 | printed | lens table of Example 7 lens table 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
