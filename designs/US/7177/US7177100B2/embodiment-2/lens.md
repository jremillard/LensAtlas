# Zoom lens, 7 elements, 6.4 to 18.29 mm

- lens: US7177100B2/embodiment-2
- source: US7177100B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.4 to 18.29
- f_number: not given
- half_field_deg: 4.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three lens group zoom lens". It has 7 elements
and 4 aspheric surfaces. The focal length is 6.4 to 18.29 mm, with a half field of 4.44 degrees. The
table gives 3 positions.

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
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.4 | not given | 4.437 | 19.56 | 7.37 | 3.97 | 2.207689 |
| 2 | 9.72 | not given | not given | 10.09 | 10.65 | 4.95 | 2.208953 |
| 3 | 18.29 | not given | not given | 3.2 | 25.23 | 1.5 | 2.2146 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.5268 | 1.5 | 1.83481 / 42.7 | element 1 |
| 2 | 9.2908 | 1.68 | air |  |
| 3 | 12.5839 | 1.45 | 1.80348 / 40.4 | element 2, asphere |
| 4 | 6.8771 | 3.46 | air | asphere |
| 5 | 12.4339 | 3.3 | 1.92286 / 18.9 | element 3 |
| 6 | 21.0432 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 8.8351 | 4.94 | 1.804 / 46.6 | element 4 |
| 9 | -22.8099 | 0.67 | 1.92286 / 20.9 | element 5 |
| 10 | 22.8099 | 1 | air |  |
| 11 | -13.8699 | 2.1 | 1.5176 / 63.5 | element 6, asphere |
| 12 | -9.54052 | d12 | air | asphere |
| 13 | 21.1457 | 2.19 | 1.48749 / 70.4 | element 7 |
| 14 | -469.053 | d14 | air |  |
| 15 | infinity | 1.11 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.8660678 | -6.9523667E-06 | 3.1585577E-05 | 1.60755606E-06 | -2.9698102E-07 | 4.3914816E-08 | 6.4334222E-10 | -2.7405864E-11 |
| 4 | -0.7319288 | -1.4097588E-04 | 6.8988909E-05 | -2.2813278E-05 | 1.4461845E-06 | 2.8702253E-09 | -1.9739497E-09 | -1.4265844E-09 |
| 11 | -0.4535235 | 1.3816145E-04 | -6.8666164E-04 | 3.1258337E-05 | 8.2172324E-06 | 8.4793344E-06 | 4.814004E-08 | -1.3067032E-07 |
| 12 | 0.5573423 | 9.5976726E-05 | 3.9916535E-04 | -1.0681592E-04 | 3.5139857E-05 | 9.2888599E-06 | 4.4093743E-09 | -2.2195194E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -3.1412951E-14 | 1.4716479E-13 | 7.4868518E-15 | 2.0861276E-14 | 1.0080857E-15 | -1.4762122E-17 | 1.6438321E-19 |
| 4 | -2.9893567E-11 | -2.1338395E-12 | -4.1157696E-14 | -7.2703527E-14 | -7.712775E-16 | -3.773275E-18 | 8.1256719E-19 |
| 11 | -3.4126437E-09 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | -6.8584761E-09 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.72 | mm | 0.0389 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 18.29 | mm | 0.0732 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
