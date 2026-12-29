# Zoom lens, 4 elements, 23.2 to 43.8 mm, f/5.5 to 6.8

- lens: US5999331A/embodiment-7
- source: US5999331A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 43.8
- f_number: 5.5 to 6.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 23.2 to 43.8 mm at f/5.5 to 6.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 23.2 | 5.5 | not given | 9.312 | 5.412517 |
| 2 | 34 | 6.2 | not given | 4.754 | 16.770452 |
| 3 | 43.8 | 6.8 | not given | 2.564 | 27.074802 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.8 | 1.7 | 1.84506 / 23.66 | element 1, asphere |
| 2 | -20.252 | 3.312 | air | asphere |
| 3 | 69.919 | 2.755 | 1.48749 / 70.44 | element 2 |
| 4 | -8.738 | 0.8 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -29.042 | 2.5 | 1.62017 / 24.01 | element 3, asphere |
| 7 | -18.275 | 3.584 | air | asphere |
| 8 | -8.924 | 0.8 | 1.72342 / 37.99 | element 4 |
| 9 | -58.279 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.6776E-06 | 6.9725E-06 | 5.081E-08 | -2.0813E-09 | -3.3754E-11 | -4.2225E-12 |
| 2 | 0 | 2.4136E-04 | 6.4669E-06 | 4.2869E-07 | -1.8713E-08 | 3.7974E-10 | -4.2225E-12 |
| 6 | 0 | 7.7958E-05 | 2.2118E-06 | 3.9015E-07 | -2.6261E-08 | 5.6827E-10 | -4.2225E-12 |
| 7 | 0 | 4.8729E-07 | 3.0491E-06 | 1.2081E-07 | -7.6666E-09 | 1.1044E-10 | -4.7104E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 34 | mm | 0.136 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 43.8 | mm | 0.175 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
