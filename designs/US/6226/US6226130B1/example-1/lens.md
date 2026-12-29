# Zoom lens, 15 elements, 1 to 15.42 mm, f/1.65 to 2.61

- lens: US6226130B1/example-1
- source: US6226130B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.42
- f_number: 1.65 to 2.61
- half_field_deg: 29.5 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements and one
aspheric surface. The focal length is 1 to 15.42 mm at f/1.65 to 2.61, with a half field of 29.5 to
2.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.5 | 0.16 | 6.89 | 3.5 | 0.7148513 |
| 2 | 6.04 | not given | not given | 5.31 | 1.75 | 2.49 | 1.734182 |
| 3 | 15.42 | 2.61 | 2.1 | 6.76 | 0.3 | 3.47 | 0.7705396 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.996 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.42 | 1.01 | 1.603112 / 60.7 | element 2 |
| 3 | -55.755 | 0.04 | air |  |
| 4 | 6.528 | 0.58 | 1.696797 / 55.5 | element 3 |
| 5 | 16.528 | d5 | air |  |
| 6 | 6.618 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.639 | 0.67 | air |  |
| 8 | -5.612 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 6.435 | 0.11 | air |  |
| 10 | 3.282 | 0.55 | 1.84666 / 23.8 | element 6 |
| 11 | -4.917 | 0.09 | air |  |
| 12 | -3.11 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 52.786 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | -4.354 | 0.14 | 1.772499 / 49.6 | element 8 |
| 16 | 7.442 | 0.44 | 1.84666 / 23.8 | element 9 |
| 17 | -12.275 | 0.39 | air |  |
| 18 | 12.057 | 0.81 | 1.583126 / 59.4 | element 10, asphere |
| 19 | -3.212 | 0.17 | 1.84666 / 23.8 | element 11 |
| 20 | -4.966 | d20 | air |  |
| 21 | 7.169 | 0.6 | 1.583126 / 59.4 | element 12 |
| 22 | -10.614 | 0.03 | air |  |
| 23 | 10.386 | 0.18 | 1.805181 / 25.4 | element 13 |
| 24 | 3.038 | 0.74 | 1.48749 / 70.2 | element 14 |
| 25 | -68.69 | 0.03 | air |  |
| 26 | 5.18 | 0.42 | 1.60342 / 38 | element 15 |
| 27 | 18.977 | 0.35 | air |  |
| 28 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 29 | infinity | 0.71 | air |  |
| 30 | infinity | 0.24 | 1.55 / 60 |  |
| 31 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 32 | infinity | 0.42 | 1.52 / 64 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -1.5954 | -2.75872E-03 | 2.79593E-04 | -1.02196E-04 | 1.5198E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 6.04 | mm | 0.0242 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 15.42 | mm | 0.0617 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 15.3005). The
  printed spaces are rounded, and the values change quickly with them.
