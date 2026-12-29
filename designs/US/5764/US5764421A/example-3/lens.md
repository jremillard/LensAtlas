# Zoom lens, 8 elements, 28.8 to 43.6 mm, f/4.12 to 5.77

- lens: US5764421A/example-3
- source: US5764421A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 43.6
- f_number: 4.12 to 5.77
- half_field_deg: 36.9 to 26.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having minimal aberration
fluctuation at short object distance". It has 8 elements and 3 aspheric surfaces. The focal length
is 28.8 to 43.6 mm at f/4.12 to 5.77, with a half field of 36.9 to 26.3 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.12 | 36.9 | 15.5065 | 8.1643 | 13.03861 |
| 2 | 35.4 | 4.88 | 31.4 | 10.7213 | 4.3095 | 21.75311 |
| 3 | 43.6 | 5.77 | 26.3 | 4.5945 | 1.574 | 30.70571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 283.8916 | 1.8 | 1.51742 / 52.41 | element 1 |
| 2 | 20.0667 | 5.863 | air |  |
| 3 | 26.7692 | 3.1 | 1.84666 / 23.78 | element 2 |
| 4 | 39.4311 | d4 | air |  |
| 5 | 13.1273 | 3.797 | 1.58313 / 59.36 | element 3, asphere |
| 6 | -15942.0717 | 0.984 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | -12.9362 | 1.469 | 1.7555 / 25.07 | element 4 |
| 9 | -171.2007 | 1.129 | air |  |
| 10 | 101.1493 | 3.363 | 1.691 / 54.84 | element 5 |
| 11 | -16.9574 | 0.5 | air | asphere |
| 12 | -37.5345 | 1.493 | 1.804 / 46.57 | element 6 |
| 13 | -29.8849 | d13 | air | asphere |
| 14 | -27.3929 | 2.6 | 1.84666 / 23.78 | element 7 |
| 15 | -17.4501 | 3.255 | air |  |
| 16 | -15.808 | 1.48 | 1.804 / 46.57 | element 8 |
| 17 | -174.6693 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 4.2844E-05 | 6.416E-07 | 1.0302E-08 |
| 11 | 0 | 8.7603E-05 | 5.7262E-07 | 3.2542E-09 |
| 13 | 0 | 7.2383E-06 | 4.8583E-08 | -5.6908E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35.4 | mm | 0.142 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 43.6 | mm | 0.174 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.039 | mm | 0.0522 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.753 | mm | 0.087 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.706 | mm | 0.123 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
