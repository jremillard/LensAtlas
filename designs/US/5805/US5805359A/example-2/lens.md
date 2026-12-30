# Camera lens, 8 elements, 28.25 mm, f/2.83

- lens: US5805359A/example-2
- source: US5805359A
- example: Example 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.25
- f_number: 2.83
- half_field_deg: 37.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 28.25 mm at f/2.83, with a half field of 37.66
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.66 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.8061 | 1.85 | 1.48749 / 70.21 | element 1 |
| 2 | 16.8902 | 3.578 | air |  |
| 3 | 24.6507 | 5.296 | 1.84666 / 23.88 | element 2 |
| 4 | 25.6113 | 5.443 | air | asphere |
| 5 | 20.1463 | 5.645 | 1.80518 / 25.43 | element 3 |
| 6 | 9.7186 | 5.253 | 1.56965 / 49.33 | element 4 |
| 7 | -48.8544 | 0.515 | air |  |
| 8 | infinity | 1.714 | air | stop |
| 9 | -19.9631 | 2.2 | 1.60323 / 42.32 | element 5 |
| 10 | 18.6011 | 4.544 | 1.7725 / 49.6 | element 6 |
| 11 | -24.3183 | 4.349 | air |  |
| 12 | 261.7147 | 2.898 | 1.6968 / 55.53 | element 7 |
| 13 | -34.6477 | 11.664 | air |  |
| 14 | -13.5483 | 0.9 | 1.48749 / 70.21 | element 8, asphere |
| 15 | -70.3472 | 9.783881 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 3.5387E-06 | 1.5947E-08 | 1.397E-11 | -2.0336E-13 |
| 14 | 0.0818 | -4.1008E-05 | 6.1779E-07 | -5.7324E-09 | 2.24E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.25 | mm | 0.113 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
