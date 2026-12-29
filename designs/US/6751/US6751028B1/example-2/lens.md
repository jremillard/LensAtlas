# Zoom lens, 11 elements, 1 to 24.54 mm, f/1.65 to 4.02

- lens: US6751028B1/example-2
- source: US6751028B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 24.54
- f_number: 1.65 to 4.02
- half_field_deg: 28.95 to 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus using the
same". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 24.54 mm at f/1.65 to
4.02, with a half field of 28.95 to 1.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.95 | 0.21 | 6.25 | 3.12 | 0.74 | 0.9367533 |
| 2 | 9.49 | not given | not given | 5.27 | 1.2 | 1.23 | 2.62 | 0.9256678 |
| 3 | 24.54 | 4.02 | 1.3 | 6.23 | 0.23 | 3.48 | 0.37 | 0.8913888 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.033 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 6.233 | 1.34 | 1.603112 / 60.6 | element 2 |
| 3 | -77.014 | 0.05 | air |  |
| 4 | 5.701 | 0.69 | 1.638539 / 55.4 | element 3 |
| 5 | 13.327 | d5 | air |  |
| 6 | 6.654 | 0.2 | 1.834 / 37.2 | element 4 |
| 7 | 1.222 | 0.69 | air |  |
| 8 | -3.818 | 0.17 | 1.834807 / 42.7 | element 5 |
| 9 | 9.572 | 0.12 | air |  |
| 10 | 2.639 | 0.64 | 1.84666 / 23.8 | element 6 |
| 11 | -3.9 | 0.01 | air |  |
| 12 | -3.497 | 0.17 | 1.804 / 46.6 | element 7 |
| 13 | 5.438 | d13 | air |  |
| 14 | infinity | 0.15 | air | stop |
| 15 | 2.264 | 1.04 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -6.688 | 0.05 | air | asphere |
| 17 | 3.418 | 0.2 | 1.84666 / 23.8 | element 9 |
| 18 | 1.995 | d18 | air |  |
| 19 | 3.275 | 0.74 | 1.51633 / 64.1 | element 10 |
| 20 | -1.95 | 0.17 | 1.805181 / 25.4 | element 11 |
| 21 | -3.563 | d21 | air |  |
| 22 | infinity | 0.81 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | -2.99695 | 2.31988E-02 | -1.67619E-03 | -5.45254E-04 | 6.7755E-04 | -1.69552E-04 |
| 16 | -7.75069 | 6.76237E-03 | 1.45357E-04 | 6.41149E-04 | -2.21028E-04 | -2.54219E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.49 | mm | 0.038 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 24.54 | mm | 0.0982 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 24.7423). The
  printed spaces are rounded, and the values change quickly with them.
