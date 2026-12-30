# Zoom lens, 6 elements, 6 to 17.3 mm, f/3.6

- lens: US6853807B2/example-3
- source: US6853807B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.3
- f_number: 3.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 6 elements and 5 aspheric surfaces. The focal length is 6 to 17.3 mm at
f/3.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 3.6 | not given | 21.244 | 3.714 | 1.5 | 6.683 | 0.997212 |
| 2 | 12 | 3.6 | not given | 4.06 | 12.381 | 9.644 | 7.055 | 0.996208 |
| 3 | 17.3 | 3.6 | not given | 0.6 | 9.898 | 21.642 | 1 | 0.993199 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.486 | 1.2 | 1.4931 / 83.58 | element 1, asphere |
| 2 | 8.054 | 2.476 | air | asphere |
| 3 | infinity | 9 | 1.84666 / 23.82 |  |
| 4 | infinity | d4 | air |  |
| 5 | 6.766 | 2.652 | 1.79719 / 45.34 | element 2 |
| 6 | 17.43 | 1 | air |  |
| 7 | infinity | 0.686 | air | stop |
| 8 | 93.83 | 0.8 | 1.84666 / 23.82 | element 3, asphere |
| 9 | 12.44 | d9 | air | asphere |
| 10 | 22.538 | 2.473 | 1.4931 / 83.58 | element 4 |
| 11 | -15.873 | d11 | air |  |
| 12 | -11.841 | 0.8 | 1.84666 / 23.82 | element 5 |
| 13 | -27.408 | 0.1 | air |  |
| 14 | 16.037 | 2.349 | 1.72904 / 52.47 | element 6 |
| 15 | -57.477 | d15 | air | asphere |
| 16 | infinity | 2 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.4017E-06 | 2.9455E-06 | -3.0412E-08 | 1.2502E-11 |
| 2 | 0 | -1.8797E-04 | -3.8877E-06 | 3.4374E-07 | -6.3589E-09 |
| 8 | 0 | 5.8124E-04 | 3.3012E-05 | -4.5331E-06 | 1.7297E-07 |
| 9 | 0 | 1.3667E-03 | 7.9666E-05 | -9.723E-06 | 7.7035E-07 |
| 15 | 0 | 6.3869E-05 | -7.1764E-05 | 3.6999E-06 | -6.6315E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 17.3 | mm | 0.0692 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A10 of surface 9.** The text prints "-0.77035E=05", with a broken exponent. Both the
  printed value and zero give a blurred image. This file has 7.7035E-07, by the pattern of Example 2
  (0.62378E=06, positive), which is sharp at positions 1 and 2. Position 3 stays blurred by about
  0.2 mm at full aperture, so another aspheric term may be misprinted.
