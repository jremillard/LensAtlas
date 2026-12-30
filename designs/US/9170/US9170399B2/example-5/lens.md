# Camera lens, 5 elements, 29.256 mm, f/3.5

- lens: US9170399B2/example-5
- source: US9170399B2
- example: Example 5, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.256
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 5
elements and 2 aspheric surfaces. The focal length is 29.256 mm at f/3.5.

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

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9219 | 1 | 1.92286 / 18.9 | element 1 |
| 2 | 13.1018 | 1.5 | air |  |
| 3 | 10 | 2.6 | 1.882997 / 40.76 | element 2 |
| 4 | 39.5181 | 2.48 | air |  |
| 5 | infinity | 4 | air | stop |
| 6 | -8.9629 | 3 | 1.80348 / 40.45 | element 3, asphere |
| 7 | -6.8958 | 2.2 | air | asphere |
| 8 | -9.0979 | 0.85 | 1.761821 / 26.52 | element 4 |
| 9 | 306.4999 | 4.7 | air |  |
| 10 | 49.0978 | 5.2 | 1.882997 / 40.76 | element 5 |
| 11 | -41.2367 | 2.48 | air |  |
| 12 | infinity | 2.8 | 1.55 / 55 |  |
| 13 | infinity | 5.886465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 8.7758248E-04 | -1.51652001E-03 | 2.76817992E-04 | 8.24763455E-06 | -3.8723576E-05 | 7.03965729E-06 | -1.04599428E-07 |
| 7 | 0 | 2.2577739E-04 | -1.6923628E-04 | -2.03990051E-06 | -1.58872888E-07 | 8.09765172E-07 | -1.64028689E-07 | -6.51270886E-08 |

| surface | A10 |
|---|---|
| 6 | -7.0157659E-08 |
| 7 | 1.02350883E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.256 | mm | 0.117 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
