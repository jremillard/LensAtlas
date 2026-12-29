# Zoom lens, 10 elements, 39.26 to 106.39 mm, f/3.89 to 8.28

- lens: US5815320A/example-5
- source: US5815320A
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.26 to 106.39
- f_number: 3.89 to 8.28
- half_field_deg: 28.85 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 39.26 to 106.39 mm at f/3.89 to 8.28, with a half field of
28.85 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 39.26 | 3.89 | 28.85 | 0.8 | 3.34 | 12.96 | 8.029043 |
| 2 | 80.01 | not given | not given | 7.17 | 3.7 | 6.11 | 25.40249 |
| 3 | 106.39 | 8.28 | 11.5 | 10.95 | 5.24 | 0.79 | 56.58235 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.99 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | -186.038 | 0.15 | air |  |
| 3 | 24.637 | 2.87 | 1.48749 / 70.2 | element 2 |
| 4 | -136.398 | d4 | air |  |
| 5 | 144.234 | 1 | 1.51633 / 64.2 | element 3 |
| 6 | 50.23 | 2.58 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -15.678 | 0.8 | 1.48749 / 70.2 | element 4 |
| 9 | 53.939 | 1.64 | air |  |
| 10 | 21.151 | 1.88 | 1.80518 / 25.4 | element 5 |
| 11 | 433.396 | 2.02 | air |  |
| 12 | 27.232 | 1 | 1.84666 / 23.8 | element 6 |
| 13 | 10.876 | 5.22 | 1.58313 / 59.4 | element 7 |
| 14 | -22.514 | d14 | air | asphere |
| 15 | -27.749 | 2.6 | 1.84666 / 23.8 | element 8 |
| 16 | -20.157 | 0.2 | air |  |
| 17 | -29.163 | 1.3 | 1.6968 / 55.5 | element 9 |
| 18 | 73733.961 | 3.48 | air |  |
| 19 | -22.636 | 1.5 | 1.6968 / 55.5 | element 10 |
| 20 | -134.051 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 5.34714E-05 | 6.61108E-08 | -7.34139E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.26 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 80.01 | mm | 0.32 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 106.39 | mm | 0.426 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 62.9985). The
  focal lengths in the zoom table (39.14, 80.01, 106.80) are those of example 3, so 80.01 mm does
  not belong to this lens. The ends are taken from the heading.
