# Zoom lens, 16 elements, 18.2 to 195 mm, f/3.51 to 5.9

- lens: US7253965B2/example-5
- source: US7253965B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.2 to 195
- f_number: 3.51 to 5.9
- half_field_deg: 39.16 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction". It has
16 elements and 3 aspheric surfaces. The focal length is 18.2 to 195 mm at f/3.51 to 5.9, with a
half field of 39.16 to 4.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 18.2 | 3.51 | 39.155 | 1.9 | 35.73783 | 5.34049 | 38.999136 |
| 2 | 68 | 5.21 | 11.385 | 38.09445 | 12.72608 | 2.10378 | 69.38352 |
| 3 | 195 | 5.9 | 4.05 | 66.25425 | 2 | 1.16996 | 80.552785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.7612 | 2 | 1.811176 / 39.75 | element 1 |
| 2 | 64.9395 | 9.1 | 1.49782 / 82.52 | element 2 |
| 3 | -357.5769 | 0.1 | air |  |
| 4 | 58.7451 | 6.5 | 1.49782 / 82.52 | element 3 |
| 5 | 363.3747 | d5 | air |  |
| 6 | -807.3947 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 200 | 1.2 | 1.816 / 46.62 | element 5 |
| 8 | 16.0238 | 6.2506 | air |  |
| 9 | -44.9207 | 1 | 1.816 / 46.62 | element 6 |
| 10 | 43.2189 | 0.2 | air |  |
| 11 | 33.5585 | 5 | 1.84666 / 23.78 | element 7 |
| 12 | -51.1115 | 0.9618 | air |  |
| 13 | -31.3843 | 1 | 1.816 / 46.62 | element 8 |
| 14 | -63.4876 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 24.2877 | 2.952 | 1.48749 / 70.23 | element 9 |
| 17 | -134.1944 | 3.2655 | air |  |
| 18 | 20.8964 | 5.0469 | 1.49782 / 82.52 | element 10 |
| 19 | -32.6565 | 1.4 | 1.85026 / 32.35 | element 11 |
| 20 | 100.9912 | 2.6002 | air |  |
| 21 | -49.6482 | 1.8194 | 1.84666 / 23.78 | element 12 |
| 22 | -24.7427 | 0.5962 | air |  |
| 23 | -27.4165 | 1.4 | 1.816 / 46.62 | element 13 |
| 24 | 109.2337 | d24 | air |  |
| 25 | 42.6596 | 4.1922 | 1.583129 / 59.46 | element 14, asphere |
| 26 | -22.8314 | 0.2 | air | asphere |
| 27 | -66.0651 | 1.3369 | 1.516798 / 64.19 | element 15 |
| 28 | -46.6922 | 1.4 | 1.6668 / 33.05 | element 16 |
| 29 | 130.6179 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -98 | 1.2581E-05 | -4.4688E-08 | 1.5674E-10 | -2.7347E-13 |
| 25 | 7.1667 | -4.8119E-05 | -6.1562E-08 | -7.5557E-10 | 0 |
| 26 | -2.1745 | -8.7558E-06 | -4.634E-08 | -2.854E-10 | -6.9848E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.2 | mm | 0.0728 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.99922 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 69.38355 | mm | 0.278 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 80.55216 | mm | 0.322 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
