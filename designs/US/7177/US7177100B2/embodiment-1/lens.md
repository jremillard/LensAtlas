# Zoom lens, 7 elements, 6.4 to 18.29 mm, f/2.9 to 4.8

- lens: US7177100B2/embodiment-1
- source: US7177100B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.4 to 18.29
- f_number: 2.9 to 4.8
- half_field_deg: 38.6 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three lens group zoom lens". It has 7 elements
and 4 aspheric surfaces. The focal length is 6.4 to 18.29 mm at f/2.9 to 4.8, with a half field of
38.6 to 14.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 6.4 | 2.9 | 38.6 | 20.72 | 9.19 | 2.214405 |
| 2 | 9.72 | not given | not given | 11.51 | 13.21 | 2.209211 |
| 3 | 18.29 | 4.8 | 14.9 | 3.2 | 23.55 | 2.220066 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.8007 | 1.2 | 1.83481 / 42.7 | element 1 |
| 2 | 9.4007 | 1.58 | air |  |
| 3 | 11.9779 | 1.4 | 1.80348 / 40.4 | element 2, asphere |
| 4 | 6.7161 | 3.45 | air | asphere |
| 5 | 12.3819 | 2.8 | 1.92286 / 18.9 | element 3 |
| 6 | 20.6923 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.3428 | 5.09 | 1.804 / 46.6 | element 4 |
| 9 | -21.6059 | 0.67 | 1.92286 / 20.9 | element 5 |
| 10 | 21.6059 | 0.88 | air |  |
| 11 | -20.1687 | 1.8 | 1.5176 / 63.5 | element 6, asphere |
| 12 | -13.1162 | d12 | air | asphere |
| 13 | 19.2776 | 2.22 | 1.48749 / 70.4 | element 7 |
| 14 | infinity | 1.5 | air |  |
| 15 | infinity | 1.11 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.981143 | 1.4628156E-04 | 1.1725652E-06 | -2.7510086E-06 | 2.0584142E-08 | 6.1709821E-08 | 6.9912408E-10 | -7.6308044E-11 | -2.7846759E-12 | 3.0334734E-14 | -5.7004328E-15 | 1.1884068E-14 | 6.836628E-16 |
| 4 | -0.656705 | -1.1290997E-05 | 1.4159479E-05 | -3.0730927E-05 | 1.502302E-06 | 2.1704052E-08 | -1.5480137E-09 | -1.2388226E-09 | -2.8084509E-11 | -2.1235912E-12 | -4.9691181E-14 | -7.2728043E-14 | -1.1028746E-15 |
| 11 | -0.796409 | 1.7251536E-04 | -5.3607945E-04 | 6.9405163E-05 | 7.827676E-06 | 7.9178787E-06 | 4.054915E-08 | -1.5915411E-07 | -4.0031367E-09 | 0 | 0 | 0 | 0 |
| 12 | 0.219653 | 2.6545502E-04 | 4.2031185E-04 | -2.4978599E-05 | 3.5870891E-05 | 9.5800549E-06 | 1.2334451E-09 | -2.3555291E-07 | -7.2762668E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 9.72 | mm | 0.0389 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 18.29 | mm | 0.0732 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A4 of surface 4 as -1.4159479E-05. With the other sign the image of a point is
  1.3 um wide per mm of focal length in place of 5.5 at the wide end and 0.4 in place of 1.2 at the
  long end, embodiment 2 has the other sign too, and no other change of one number does it. So the
  printed sign is a misprint. The table has the corrected number.
