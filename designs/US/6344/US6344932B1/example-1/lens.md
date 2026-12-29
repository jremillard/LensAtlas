# Zoom lens, 10 elements, 1 to 9.67 mm, f/1.66 to 2.58

- lens: US6344932B1/example-1
- source: US6344932B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.67
- f_number: 1.66 to 2.58
- half_field_deg: 26.55 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 10 elements and 4 aspheric surfaces. The focal length is 1 to 9.67 mm at f/1.66 to
2.58, with a half field of 26.55 to 2.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 26.55 | 0.14 | 2.7 | 1.25 | 0.61 | 0.50323 |
| 2 | 5.65 | not given | not given | 2.07 | 0.77 | 0.6 | 1.27 | 0.498313 |
| 3 | 9.67 | 2.58 | 2.95 | 2.44 | 0.4 | 1.41 | 0.45 | 0.498479 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.307 | 0.19 | 1.84666 / 23.8 | element 1 |
| 2 | 3.557 | 0.98 | 1.696797 / 55.5 | element 2 |
| 3 | -44.962 | 0.05 | air |  |
| 4 | 3.356 | 0.62 | 1.696797 / 55.5 | element 3 |
| 5 | 9.34 | d5 | air |  |
| 6 | 6.253 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 1.089 | 0.47 | air |  |
| 8 | -1.361 | 0.26 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.41 | 0.42 | 1.84666 / 23.8 | element 6 |
| 10 | 19.083 | d10 | air |  |
| 11 | infinity | 0.22 | air | stop |
| 12 | 1.326 | 0.9 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -6.127 | 0.04 | air | asphere |
| 14 | 1.942 | 0.15 | 1.84666 / 23.8 | element 8 |
| 15 | 1.168 | d15 | air |  |
| 16 | 2.116 | 0.72 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -1.94 | 0.14 | 1.84666 / 23.8 | element 10 |
| 18 | -4.214 | d18 | air |  |
| 19 | infinity | 0.82 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -6.93171 | -3.14991E-01 | 5.301E-02 | 6.65463E-01 | -7.05042E-01 | -7.24496E-01 |
| 12 | -1.85899 | 4.04932E-02 | 2.68019E-03 | -2.515E-03 | -1.84509E-04 | 0 |
| 13 | -2.33744 | 2.75525E-03 | 2.33213E-02 | -1.89844E-02 | 4.65385E-03 | 0 |
| 16 | -8.24578 | 8.86244E-02 | -6.1889E-02 | -1.11389E-02 | 1.01043E-01 | -8.37487E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 5.65 | mm | 0.0226 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 9.67 | mm | 0.0387 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
