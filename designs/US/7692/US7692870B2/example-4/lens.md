# Zoom lens, 13 elements, 1 to 22.53 mm, f/2.87 to 4.42

- lens: US7692870B2/example-4
- source: US7692870B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 22.53
- f_number: 2.87 to 4.42
- half_field_deg: 37.1 to 1.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 2 aspheric surfaces. The focal length is 1 to 22.53 mm at f/2.87 to 4.42, with a half
field of 37.1 to 1.79 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d13 | d18 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 37.1 | 0.14 | 8.417 | 0.299 | 0.287 | 2.191 | 1.395 | 0.222396 |
| 2 | 4.624 | not given | 8.785 | 5.241 | 2.614 | 0.028 | 2.218 | 1.033 | 2.553 | 0.221113 |
| 3 | 10.82 | not given | 3.81 | 7.6 | 0.386 | 0.9 | 2.99 | 0.832 | 2.754 | 0.217301 |
| 4 | 22.53 | 4.42 | 1.795 | 8.731 | 0.373 | 0.514 | 3.376 | 2.314 | 1.272 | 0.205785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.145 | 0.261 | 1.90366 / 31.1 | element 1 |
| 2 | 8.22 | 0.851 | 1.497 / 81.6 | element 2 |
| 3 | -65.476 | 0.037 | air |  |
| 4 | 7.563 | 0.627 | 1.603 / 65.5 | element 3 |
| 5 | 31.906 | d5 | air |  |
| 6 | 9.199 | 0.136 | 1.883 / 40.8 | element 4 |
| 7 | 1.685 | 0.966 | air |  |
| 8 | -5.34 | 0.112 | 1.755 / 52.3 | element 5 |
| 9 | 6.732 | 0.054 | air |  |
| 10 | 3.565 | 0.494 | 1.92286 / 20.8 | element 6 |
| 11 | -230.842 | 0.112 | 1.7725 / 49.6 | element 7 |
| 12 | 12.373 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 3.048 | 0.746 | 1.618 / 63.4 | element 8, asphere |
| 15 | -6.125 | 0.493 | air |  |
| 16 | 2.921 | 0.424 | 1.618 / 63.4 | element 9 |
| 17 | -2.051 | 0.112 | 1.59551 / 39.2 | element 10 |
| 18 | 1.735 | d18 | air |  |
| 19 | -836.036 | 0.112 | 1.6968 / 55.3 | element 11 |
| 20 | 6.196 | d20 | air |  |
| 21 | 2.786 | 0.616 | 1.58913 / 61.3 | element 12, asphere |
| 22 | -3.951 | 0.103 | 1.92286 / 20.8 | element 13 |
| 23 | -5.749 | d23 | air |  |
| 24 | infinity | 0.267 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 2 | -1.83439E-02 | -2.87054E-03 | -1.13602E-04 | -2.21056E-04 |
| 21 | -4.5634 | 1.77025E-02 | -5.35615E-04 | -2.83188E-03 | 1.18958E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 4.624 | mm | 0.0185 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 10.82 | mm | 0.0433 | printed | lens table of Example 4 in text.md |
| f_4 | focal length | position 4 | 22.53 | mm | 0.0901 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_4` (calculated 22.6248). The
  patent means something else, or the number was misread.
