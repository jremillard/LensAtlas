# Zoom lens, 10 elements, 1 to 9.68 mm, f/1.66 to 2.92

- lens: US6587280B2/example-4
- source: US6587280B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.68
- f_number: 1.66 to 2.92
- half_field_deg: 28.25 to 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical device using the same".
It has 10 elements and 4 aspheric surfaces. The focal length is 1 to 9.68 mm at f/1.66 to 2.92, with
a half field of 28.25 to 3.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 28.25 | 0.12 | 1.44 | 0.28 | 1.03 | 1.38 | 0.040106 |
| 2 | 2.06 | not given | not given | 1.39 | 0.35 | 0.81 | 0.64 | 1.77 | 0.035584 |
| 3 | 9.68 | 2.92 | 3.15 | 2.86 | 0.15 | 0.17 | 1.29 | 1.12 | 0.030995 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.008 | 0.19 | 1.84666 / 23.9 | element 1 |
| 2 | 3.796 | 0.86 | 1.696797 / 55.5 | element 2 |
| 3 | -27.09 | 0.04 | air |  |
| 4 | 3.283 | 0.56 | 1.696797 / 55.5 | element 3 |
| 5 | 7.138 | d5 | air |  |
| 6 | 5.166 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.897 | 0.45 | air |  |
| 8 | -1.169 | 0.27 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.387 | 0.33 | 1.84666 / 23.9 | element 6 |
| 10 | -179.4 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 1.288 | 0.83 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -4.006 | 0.04 | air | asphere |
| 14 | 1.914 | 0.13 | 1.92286 / 18.9 | element 8 |
| 15 | 1.255 | d15 | air |  |
| 16 | 2.524 | 0.55 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -2.035 | 0.12 | 1.92286 / 18.9 | element 10 |
| 18 | -3.009 | d18 | air |  |
| 19 | infinity | 0.38 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.15 | 1.55232 / 63.4 |  |
| 21 | infinity | 0.18 | 1.55671 / 58.6 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 2.83999 | 2.55367E-01 | 2.19716E-01 | 6.63025E-01 | 4.70262E+00 | 2.947E-01 |
| 12 | -1.68108 | 1.95852E-02 | 1.12294E-02 | -1.8817E-03 | 4.92681E-03 | 0 |
| 13 | -7.08793 | 5.38005E-03 | 1.05589E-02 | 1.11056E-02 | -2.16706E-03 | 0 |
| 16 | -11.4258 | 4.92182E-02 | -2.45048E-02 | -2.69229E-02 | -1.26753E-02 | 5.04958E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 2.06 | mm | 0.00824 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 9.68 | mm | 0.0387 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
