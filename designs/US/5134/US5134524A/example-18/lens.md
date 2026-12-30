# Zoom lens, 8 elements, 1 to 5.56 mm, f/1.8 to 2.4

- lens: US5134524A/example-18
- source: US5134524A
- example: Example 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.56
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 8 elements
and 4 aspheric surfaces. The focal length is 1 to 5.56 mm at f/1.8 to 2.4, with a half field of
24.55 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.19 | 1.91 | 1.06 | 1.010645 |
| 2 | 2.59 | not given | not given | 1.93 | 0.85 | 0.77 | 1.304474 |
| 3 | 5.56 | 2.4 | 4.7 | 2.96 | 0.22 | 1.11 | 0.961056 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.439 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 2.919 | 0.107 | air |  |
| 3 | 2.426 | 0.731 | 1.60311 / 60.7 | element 2, asphere |
| 4 | -7.329 | d4 | air | asphere |
| 5 | -11.774 | 0.086 | 1.834 / 37.2 | element 3 |
| 6 | 0.979 | 0.242 | air |  |
| 7 | -1.647 | 0.086 | 1.53172 / 48.9 | element 4 |
| 8 | 1.196 | 0.247 | 1.84666 / 23.9 | element 5 |
| 9 | -13.072 | d9 | air |  |
| 10 | infinity | 0.14 | air | stop |
| 11 | 1.369 | 0.301 | 1.51633 / 64.1 | element 6, asphere |
| 12 | 9.697 | d12 | air |  |
| 13 | 2.054 | 0.086 | 1.84666 / 23.9 | element 7 |
| 14 | 1.028 | 0.016 | air |  |
| 15 | 1.087 | 0.462 | 1.60311 / 60.7 | element 8 |
| 16 | -2.475 | 0.537 | air | asphere |
| 17 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.508E-03 | -4.071E-04 | -6.829E-05 |
| 4 | 0 | 4.433E-03 | -1.799E-05 | -2.63E-05 |
| 11 | 0 | -6.11E-02 | -1.769E-02 | -8.49E-03 |
| 16 | 0 | 3.37E-02 | 1.108E-03 | -9.75E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 18 in text.md |
| f_2 | focal length | position 2 | 2.59 | mm | 0.0104 | printed | lens table of Example 18 in text.md |
| f_3 | focal length | position 3 | 5.56 | mm | 0.0222 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 5.58494). The
  patent means something else, or the number was misread.
