# Zoom lens, 9 elements, 1 to 9.49 mm, f/2 to 2.2

- lens: US5638216A/example-4
- source: US5638216A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.49
- f_number: 2 to 2.2
- half_field_deg: 28.7 to 3.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 9.49 mm at f/2 to 2.2, with a half field of 28.7 to 3.3 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 28.7 | 0.15 | 3.3 | 1.28 | 0.800136 |
| 2 | 3.27 | not given | not given | 2.08 | 1.37 | 0.62 | 1.460577 |
| 3 | 9.49 | 2.2 | 3.3 | 3.21 | 0.24 | 1.36 | 0.717734 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.2104 | 0.1709 | 1.80518 / 25.4 | element 1 |
| 2 | 4.2217 | 0.9658 | 1.60311 / 60.7 | element 2 |
| 3 | -28.1894 | 0.0342 | air |  |
| 4 | 3.4149 | 0.5641 | 1.6968 / 55.5 | element 3 |
| 5 | 7.5484 | d5 | air |  |
| 6 | 2.9365 | 0.1026 | 1.7725 / 49.6 | element 4 |
| 7 | 1.1496 | 0.5897 | air |  |
| 8 | -2.0583 | 0.0855 | 1.6968 / 55.5 | element 5 |
| 9 | 1.6011 | 0.188 | air |  |
| 10 | 2.0214 | 0.2906 | 1.84666 / 23.8 | element 6 |
| 11 | 8.3681 | d11 | air |  |
| 12 | infinity | 0.2222 | air | stop |
| 13 | 2.6892 | 0.4957 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -5.9691 | d14 | air |  |
| 15 | 2.2183 | 0.0855 | 1.84666 / 23.8 | element 8 |
| 16 | 1.1137 | 0.0308 | air |  |
| 17 | 1.2494 | 0.547 | 1.58313 / 59.4 | element 9 |
| 18 | -3.8767 | 0.8034 | air | asphere |
| 19 | infinity | 0.906 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2.46977 | -3.18999E-02 | -1.25593E-02 | 1.94273E-03 | -3.04251E-03 |
| 18 | 9.61538 | -1.75736E-03 | -1.77114E-02 | -4.14094E-02 | 2.02215E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 3.27 | mm | 0.0131 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 9.49 | mm | 0.038 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
