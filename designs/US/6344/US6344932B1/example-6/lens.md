# Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.84

- lens: US6344932B1/example-6
- source: US6344932B1
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.74
- f_number: 1.65 to 2.84
- half_field_deg: 28.25 to 2.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 1 to 11.74 mm at f/1.65 to
2.84, with a half field of 28.25 to 2.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.25 | 0.12 | 3.12 | 1.61 | 1.19 | 0.1706349 |
| 2 | 6.26 | not given | not given | 2.45 | 0.79 | 0.67 | 2.13 | 0.1705564 |
| 3 | 11.74 | 2.84 | 2.6 | 2.89 | 0.35 | 1.81 | 0.99 | 0.1999681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.747 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 3.961 | 1.27 | 1.696797 / 55.5 | element 2 |
| 3 | -41.754 | 0.04 | air |  |
| 4 | 3.151 | 0.62 | 1.603112 / 60.6 | element 3 |
| 5 | 6.914 | d5 | air |  |
| 6 | 5.095 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 1.037 | 0.54 | air |  |
| 8 | -1.566 | 0.28 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.339 | 0.41 | 1.84666 / 23.8 | element 6 |
| 10 | 22.243 | d10 | air |  |
| 11 | infinity | 0.19 | air | stop |
| 12 | 2.178 | 0.88 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -2.476 | 0.12 | 1.84666 / 23.8 | element 8 |
| 14 | -3.174 | 0.04 | air |  |
| 15 | 2.304 | 0.14 | 1.84666 / 23.8 | element 9 |
| 16 | 1.773 | d16 | air |  |
| 17 | 2.676 | 0.12 | 1.84666 / 23.8 | element 10 |
| 18 | 1.527 | 0.64 | 1.58313 / 59.4 | element 11 |
| 19 | -6.039 | d19 | air | asphere |
| 20 | infinity | 0.71 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -3.80405 | -1.06002E-01 | -4.26638E-01 | 2.57527E+00 | -7.02514E+00 | 6.79594E+00 |
| 12 | -2.43407 | -5.05963E-03 | 2.13343E-03 | -1.34666E-03 | 4.49802E-05 | 0 |
| 19 | -94.0689 | -5.09988E-02 | 6.24664E-02 | -3.39619E-02 | -3.88921E-02 | 4.24493E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 6.26 | mm | 0.025 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 11.74 | mm | 0.047 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 11.6474). The
  printed spaces are rounded, and the values change quickly with them.
