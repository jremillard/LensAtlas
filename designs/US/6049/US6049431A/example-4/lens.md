# Zoom lens, 10 elements, 1 to 12 mm, f/1.85 to 2.15

- lens: US6049431A/example-4
- source: US6049431A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12
- f_number: 1.85 to 2.15
- half_field_deg: 36.6 to 3.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 12 mm at f/1.85 to 2.15, with a half field of 36.6 to 3.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 36.6 | 0.29 | 5.43 | 1.72 | 0.822475 |
| 2 | 5.43 | not given | not given | 4.29 | 1.43 | 0.42 | 2.129532 |
| 3 | 12 | 2.15 | 3.55 | 5.41 | 0.31 | 1.12 | 1.424406 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.442 | 0.52 | 1.84666 / 23.8 | element 1 |
| 2 | 8.468 | 1.53 | air |  |
| 3 | 9.177 | 1.79 | 1.496999 / 81.6 | element 2 |
| 4 | -84.293 | 0.06 | air |  |
| 5 | 11.858 | 0.94 | 1.603112 / 60.7 | element 3 |
| 6 | 103.797 | 0.06 | air |  |
| 7 | 6.779 | 0.82 | 1.772499 / 49.6 | element 4 |
| 8 | 15.808 | d8 | air |  |
| 9 | 24.112 | 0.18 | 1.882997 / 40.8 | element 5 |
| 10 | 1.877 | 0.78 | air |  |
| 11 | -2.755 | 0.18 | 1.696797 / 55.5 | element 6 |
| 12 | 3.101 | 0.27 | air |  |
| 13 | 3.933 | 0.45 | 1.84666 / 23.8 | element 7 |
| 14 | -27.38 | d14 | air |  |
| 15 | infinity | 0.33 | air | stop |
| 16 | 3.248 | 0.67 | 1.583126 / 59.4 | element 8, asphere |
| 17 | -12.289 | d17 | air |  |
| 18 | 3.706 | 0.21 | 1.84666 / 23.8 | element 9 |
| 19 | 1.588 | 0.04 | air |  |
| 20 | 1.722 | 0.94 | 1.583126 / 59.4 | element 10 |
| 21 | -4.481 | 1.21 | air | asphere |
| 22 | infinity | 1.17 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -1.876 | -2.094E-04 | -1.492E-04 | -1.901E-04 | 5.254E-05 |
| 21 | -4.791 | -9.757E-03 | -1.743E-03 | -2.056E-03 | -2.324E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.43 | mm | 0.0217 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 5.47474). The
  patent means something else, or the number was misread.
