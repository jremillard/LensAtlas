# Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5684638A/example-6
- source: US5684638A
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having high zoom
ratio". It has 6 elements and 5 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to 9.2,
with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 13.924 | 8.807041 |
| 2 | 63 | 6.5 | 18.9 | 7.13 | 30.135204 |
| 3 | 105 | 9.2 | 11.6 | 2.999 | 65.969812 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 169.47 | 2 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 65.946 | 2.5 | air | asphere |
| 3 | -367.488 | 4 | 1.801 / 34.97 | element 2 |
| 4 | 22.822 | 3.2 | 1.56873 / 63.16 | element 3 |
| 5 | -24.472 | 0.2 | air |  |
| 6 | -165.85 | 3 | 1.56883 / 56.34 | element 4 |
| 7 | -17.64 | 1 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -85.861 | 3 | 1.58423 / 30.49 | element 5, asphere |
| 10 | -31.341 | 5 | air |  |
| 11 | -11.604 | 1.8 | 1.72916 / 54.68 | element 6, asphere |
| 12 | -137.123 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.0684E-04 | -4.3984E-07 | 6.7556E-09 | 1.3382E-11 |
| 2 | 0 | -1.4901E-04 | 2.6974E-08 | 9.4091E-09 | -1.5874E-11 |
| 7 | 0 | -8.5809E-06 | 7.3875E-08 | -6.2773E-10 | 0 |
| 9 | 0 | 3.5461E-05 | 3.4989E-07 | 4.6153E-10 | 0 |
| 11 | 0.1237 | 2.7011E-05 | 2.3684E-08 | 1.5315E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.8 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.1 | mm | 0.12 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 66 | mm | 0.264 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
