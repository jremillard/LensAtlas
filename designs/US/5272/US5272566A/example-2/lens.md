# Zoom lens, 8 elements, 36.2 to 101.15 mm, f/4.65 to 6.73

- lens: US5272566A/example-2
- source: US5272566A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.15
- f_number: 4.65 to 6.73
- half_field_deg: 30.07 to 11.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 36.2 to 101.15 mm at f/4.65 to 6.73, with a half field
of 30.07 to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 30.07 | 4.058 | 13.996 | 6.999654 |
| 2 | 60.5 | 5.59 | 19.32 | 14.945 | 7.039 | 23.33177 |
| 3 | 101.15 | 6.73 | 11.95 | 20.342 | 2 | 51.730461 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.2975 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 17.2668 | 0.15 | air |  |
| 3 | 16.7868 | 3.2 | 1.6968 / 56.49 | element 2 |
| 4 | 33.9222 | d4 | air |  |
| 5 | -22.8567 | 1.5503 | 1.8044 / 39.58 | element 3 |
| 6 | 18.1948 | 2.0135 | 1.84666 / 23.78 | element 4 |
| 7 | -1742.5579 | 1.0116 | air |  |
| 8 | infinity | 2.0791 | air | stop |
| 9 | 15.0662 | 2.6965 | 1.80518 / 25.43 | element 5 |
| 10 | 8.8128 | 6 | 1.617 / 62.79 | element 6 |
| 11 | -23.051 | d11 | air | asphere |
| 12 | -18.211 | 3 | 1.84666 / 23.78 | element 7, asphere |
| 13 | -14.4999 | 2.0442 | air |  |
| 14 | -12.3395 | 1.4 | 1.6968 / 56.49 | element 8 |
| 15 | -355.1925 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 5.8707E-05 | 9.21E-07 | -3.3567E-08 | 5.4129E-10 |
| 12 | 0 | 2.1851E-05 | 3.9988E-07 | -4.4141E-09 | 2.7098E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.24 | mm | 0.093 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 101.15 | mm | 0.405 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.082 | mm | 0.208 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 51.7305). The
  patent means something else, or the number was misread.
