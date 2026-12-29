# Zoom lens, 6 elements, 5.81 to 15.98 mm, f/2.9 to 5

- lens: US6943960B2/embodiment-2
- source: US6943960B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.81 to 15.98
- f_number: 2.9 to 5
- half_field_deg: 31.15 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens including at least one
aspheric lens surface". It has 6 elements and 2 aspheric surfaces. The focal length is 5.81 to 15.98
mm at f/2.9 to 5, with a half field of 31.15 to 11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.81 | 2.9 | 31.15 | 14.59 | 5.38 | 0.009159182 |
| 2 | 9.64 | not given | not given | 7.24 | 9.48 | 0.01355219 |
| 3 | 15.98 | 5 | 11.85 | 2.83 | 16.26 | 0.01095789 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 407.8429 | 1 | 1.80348 / 40.4 | element 1 |
| 2 | 5.7054 | 2.19 | air |  |
| 3 | 8.2507 | 1.81 | 1.92286 / 20.9 | element 2 |
| 4 | 13.8073 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.4784 | 3.57 | 1.713 / 53.9 | element 3 |
| 7 | -5.4784 | 0.56 | 1.6668 / 33.1 | element 4 |
| 8 | 7.1924 | 0.15 | air |  |
| 9 | 6.0289 | 1.05 | 1.50869 / 56 | element 5, asphere |
| 10 | 8.1296 | d10 | air | asphere |
| 11 | 19.8035 | 1.77 | 1.48749 / 70.2 | element 6 |
| 12 | -34.6993 | 3.92 | air |  |
| 13 | infinity | 0.91 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -6.0453318 | 2.9793278E-03 | -2.7004844E-04 | -1.5257602E-05 | -1.7165122E-07 |
| 10 | -0.9971455 | 3.3602408E-03 | 1.0036066E-05 | -1.7692234E-05 | -1.3898743E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.81 | mm | 0.0232 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.64 | mm | 0.0386 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 15.98 | mm | 0.0639 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
