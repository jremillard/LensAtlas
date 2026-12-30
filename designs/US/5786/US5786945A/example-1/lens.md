# Zoom lens, 5 elements, 38.99 to 68.23 mm, f/6 to 10.27

- lens: US5786945A/example-1
- source: US5786945A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.99 to 68.23
- f_number: 6 to 10.27
- half_field_deg: 28.36 to 17.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 38.99 to 68.23 mm at f/6 to 10.27, with a half field of 28.36
to 17.64 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 38.99 | 6 | 28.36 | 13.419 | 6.132424 |
| 2 | 51.6 | 7.92 | 22.62 | 6.488 | 20.553012 |
| 3 | 68.23 | 10.27 | 17.64 | 1.263 | 39.576585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.9281 | 1.748 | 1.741 / 52.65 | element 1 |
| 2 | 20.5711 | 1.8847 | air |  |
| 3 | -171.5381 | 1.2869 | 1.58423 / 30.49 | element 2, asphere |
| 4 | 23.1097 | 3.6542 | air |  |
| 5 | 42.9606 | 4.1814 | 1.49241 / 57.66 | element 3 |
| 6 | -14.6091 | 1 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -55.3438 | 3.0826 | 1.49241 / 57.66 | element 4, asphere |
| 9 | -60.1255 | 7.7437 | air |  |
| 10 | -10.933 | 1.8814 | 1.49241 / 57.66 | element 5 |
| 11 | -28.7817 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -9.1119E-05 | -6.2099E-07 | 1.0269E-08 | -8.7293E-11 |
| 8 | 0 | 4.3287E-05 | 2.7643E-07 | 3.819E-10 | 5.3172E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.99 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.132 | mm | 0.0245 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.554 | mm | 0.0822 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 68.23 | mm | 0.273 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.577 | mm | 0.158 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
