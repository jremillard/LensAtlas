# Zoom lens, 7 elements, 38.898 to 155.098 mm, f/4.59 to 13.61

- lens: US6342975B1/example-2
- source: US6342975B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.898 to 155.098
- f_number: 4.59 to 13.61
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 7 elements and 7
aspheric surfaces. The focal length is 38.898 to 155.098 mm at f/4.59 to 13.61. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 38.898 | 4.589 | not given | 0.5 | 14.4267 | 8.177011 |
| 2 | 78.139 | 7.542 | not given | 6.6003 | 7.0558 | 33.770061 |
| 3 | 155.098 | 13.609 | not given | 10.4506 | 2.5154 | 82.40651 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.0505 | 2.253 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 19.6191 | 0.5541 | air | asphere |
| 3 | 46.9047 | 2.7 | 1.497 / 81.54 | element 2, asphere |
| 4 | -26.7657 | d4 | air |  |
| 5 | -28.1703 | 0.44 | 1.762 / 40.1 | element 3 |
| 6 | 16.0985 | 0.1 | air |  |
| 7 | 11.5619 | 3.5455 | 1.6393 / 44.87 | element 4 |
| 8 | -238.6297 | 1.2367 | air | asphere |
| 9 | infinity | 0.9307 | air | stop |
| 10 | -109.3895 | 1.65 | 1.48749 / 70.23 | element 5 |
| 11 | -11.8348 | d11 | air |  |
| 12 | -9.8876 | 4.2726 | 1.84666 / 23.78 | element 6, asphere |
| 13 | -10.1416 | 0.155 | air | asphere |
| 14 | -10.061 | 0.8 | 1.618 / 63.33 | element 7, asphere |
| 15 | -145.2519 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.7665E-04 | -2.7632E-06 | 2.8716E-08 | -3.3721E-11 |
| 2 | 0 | -2.7828E-04 | -4.5341E-06 | 4.2504E-08 | 4.0492E-10 |
| 3 | 0 | 8.8737E-05 | -2.2425E-06 | -3.3979E-08 | 1.1953E-09 |
| 8 | 0 | 1.9698E-04 | 2.3291E-06 | -6.7778E-08 | 1.336E-09 |
| 12 | 0 | 1.1832E-04 | 1.0267E-06 | -4.302E-08 | 7.3191E-11 |
| 13 | 0 | 6.8366E-05 | 3.3461E-06 | -4.0992E-08 | 2.9125E-10 |
| 14 | 0 | 5.794E-05 | 4.0272E-06 | -5.2717E-08 | 3.6941E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.898 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.177 | mm | 0.0327 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 78.139 | mm | 0.313 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.771 | mm | 0.135 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 155.098 | mm | 0.62 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.414 | mm | 0.33 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
