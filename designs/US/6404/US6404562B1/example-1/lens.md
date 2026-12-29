# Zoom lens, 5 elements, 39.5 to 86.6 mm, f/4.93 to 10.81

- lens: US6404562B1/example-1
- source: US6404562B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 86.6
- f_number: 4.93 to 10.81
- half_field_deg: 28.15 to 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 5 elements and 4 aspheric
surfaces. The focal length is 39.5 to 86.6 mm at f/4.93 to 10.81, with a half field of 28.15 to 14.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.5 | 4.93 | 28.15 | 13.99 | 8.757918 |
| 2 | 58.52 | not given | not given | 7.6 | 26.600038 |
| 3 | 86.6 | 10.81 | 14.1 | 3.3 | 52.926316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.788 | 1.7 | 1.497 / 56 | element 1, asphere |
| 2 | 28.834 | 2.7 | air | asphere |
| 3 | 29.89 | 1.2 | 1.80518 / 25.4 | element 2 |
| 4 | 16.019 | 5.7 | air |  |
| 5 | 39.063 | 3.2 | 1.51823 / 59 | element 3 |
| 6 | -14.401 | d6 | air |  |
| 7 | -133 | 2 | 1.497 / 56 | element 4, asphere |
| 8 | -133.664 | 8 | air | asphere |
| 9 | -10.939 | 1.1 | 1.7432 / 49.3 | element 5 |
| 10 | -24.956 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.954 | -8.5414E-05 | -5.5834E-07 | 5.022E-09 | -5.2875E-11 |
| 2 | 10.496 | -3.5629E-05 | -5.1437E-07 | 1.2624E-08 | -2.0548E-10 |
| 7 | 0 | 6.2259E-05 | 1.3884E-06 | -2.5428E-08 | 1.9474E-10 |
| 8 | 0 | 1.1076E-04 | 1.2035E-06 | -2.2119E-08 | 1.5124E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.77 | mm | 0.0351 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 58.52 | mm | 0.234 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.77 | mm | 0.0351 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 86.6 | mm | 0.346 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.77 | mm | 0.0433 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 26.6), `bf_3`
  (calculated 52.9263). The patent means something else, or the number was misread.
