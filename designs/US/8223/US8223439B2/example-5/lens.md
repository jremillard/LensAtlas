# Zoom lens, 12 elements, 8.6 to 15.01 mm, f/4.05

- lens: US8223439B2/example-5
- source: US8223439B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.6 to 15.01
- f_number: 4.05
- half_field_deg: 87.8 to 90.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup apparatus
having the optical system". It has 12 elements and one aspheric surface. The focal length is 8.6 to
15.01 mm at f/4.05, with a half field of 87.8 to 90.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d23 |
|---|---|---|---|---|---|
| 1 | 8.6 | 4.05 | 87.8 | 13.27 | 39.991409 |
| 2 | 11.44 | 4.05 | 84.3 | 6.73 | 47.1811 |
| 3 | 15.01 | 4.05 | 90.2 | 2.01 | 56.236224 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62 | 2.6 | 1.804 / 46.6 | element 1 |
| 2 | 18.1 | 15.87 | air |  |
| 3 | 44.27 | 1.8 | 1.804 / 46.6 | element 2 |
| 4 | 15.51 | 5.29 | air |  |
| 5 | -37.971 | 1.26 | 1.497 / 81.5 | element 3 |
| 6 | 13.995 | 7 | 1.8061 / 33.3 | element 4 |
| 7 | -39.484 | 1.63 | air |  |
| 8 | -21.577 | 1.3 | 1.883 / 40.8 | element 5 |
| 9 | -953.223 | d9 | air |  |
| 10 | infinity | 0.3 | air |  |
| 11 | 21.1 | 2 | 1.6727 / 32.1 | element 6 |
| 12 | -139.71 | 0.99 | air |  |
| 13 | infinity | 1.99 | air | stop |
| 14 | -32.692 | 0.84 | 1.883 / 40.8 | element 7 |
| 15 | 13.413 | 3.31 | 1.5927 / 35.3 | element 8 |
| 16 | -68.214 | 0.28 | air |  |
| 17 | 34.223 | 4.6 | 1.48749 / 70.2 | element 9 |
| 18 | -10.556 | 1.12 | 1.8061 / 33.3 | element 10 |
| 19 | -104.234 | 0.22 | air |  |
| 20 | 103.46 | 4.97 | 1.497 / 81.5 | element 11 |
| 21 | -15.066 | 0.33 | air |  |
| 22 | 123.95 | 2.43 | 1.58313 / 59.4 | element 12, asphere |
| 23 | -42.35 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -1.80715E-05 | -1.97404E-08 | -4.11291E-11 | -2.64822E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.99 | mm | 0.16 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 11.44 | mm | 0.0458 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.17 | mm | 0.189 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 15.01 | mm | 0.06 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.22 | mm | 0.225 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
