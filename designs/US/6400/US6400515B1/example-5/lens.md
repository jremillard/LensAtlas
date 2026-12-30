# Zoom lens, 11 elements, 3.8 to 21.7 mm, f/2.34 to 2.88

- lens: US6400515B1/example-5
- source: US6400515B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 21.7
- f_number: 2.34 to 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system, image taking apparatus, and
method for converting frame-format in a taking optical system". It has 11 elements and 5 aspheric
surfaces. The focal length is 3.8 to 21.7 mm at f/2.34 to 2.88. The table gives 3 positions.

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
| 1 | 3.8 | 2.34 | not given | 0.5 | 13.134 | 3.925 | 1.731 | 3.463328 |
| 2 | 9 | 2.52 | not given | 7.99 | 5.644 | 2.101 | 3.554 | 3.471088 |
| 3 | 21.7 | 2.88 | not given | 13.134 | 0.5 | 0.2 | 5.455 | 3.461483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.893 | 0.8 | 1.8335 / 21 | element 1 |
| 2 | 20.854 | 2.933 | 1.48749 / 70.44 | element 2 |
| 3 | 3458.532 | 0.1 | air |  |
| 4 | 18.532 | 2.028 | 1.75409 / 51.58 | element 3 |
| 5 | 52.594 | d5 | air |  |
| 6 | 54.228 | 0.75 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 5.734 | 3.716 | air | asphere |
| 8 | -9.442 | 0.7 | 1.51435 / 54.87 | element 5 |
| 9 | 10.231 | 1.262 | 1.8335 / 21 | element 6 |
| 10 | 82.356 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 12.294 | 1.696 | 1.70084 / 26.54 | element 7 |
| 13 | -12.693 | 1 | 1.84666 / 23.82 | element 8 |
| 14 | 22.033 | d14 | air | asphere |
| 15 | 6.741 | 5.913 | 1.50423 / 59.67 | element 9 |
| 16 | -9.98 | 1.116 | air |  |
| 17 | -6.796 | 1 | 1.84666 / 23.82 | element 10, asphere |
| 18 | -127.113 | 0.1 | air | asphere |
| 19 | 12.962 | 3.236 | 1.61322 / 48.97 | element 11 |
| 20 | -7.908 | d20 | air |  |
| 21 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.7992E-04 | 2.1097E-06 | -6.0366E-08 | 0 |
| 7 | 0 | 1.0422E-04 | 7.1873E-06 | 6.7492E-07 | 0 |
| 14 | 0 | 2.0982E-05 | 1.0888E-05 | -1.961E-06 | 1.2639E-07 |
| 17 | 0 | -8.203E-04 | 2.7014E-05 | -4.0805E-07 | 0 |
| 18 | 0 | 2.6263E-04 | 4.2079E-05 | -4.9132E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 21.7 | mm | 0.0868 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 18, A8. The table of this example prints -4.9132E-06. The patent
  prints the same digits in another place as -4.9132E-07. With that the blur on the axis is about 12
  times smaller, and over the field about 34 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
