# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to -2.65

- lens: US5363242A/example-6
- source: US5363242A
- example: Example 6, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.85 to -2.65
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 9
elements and 3 aspheric surfaces. The focal length is 1 to 7.6 mm at f/1.85 to -2.65, with a half
field of 27 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 27 | 0.24 | 2.49 | 0.96 | 1.111484 |
| 2 | 7.6 | -2.65 | not given | 2.54 | 0.19 | 1.02 | 1.04957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.535 | 0.1562 | 1.80518 / 25.4 | element 1 |
| 2 | 3.144 | 0.5833 | 1.60311 / 60.7 | element 2 |
| 3 | -60.504 | 0.0417 | air |  |
| 4 | 2.951 | 0.4167 | 1.7725 / 49.6 | element 3 |
| 5 | 8.713 | d5 | air |  |
| 6 | 4.607 | 0.125 | 1.883 / 40.8 | element 4 |
| 7 | 0.814 | 0.4535 | air |  |
| 8 | -1.338 | 0.125 | 1.51742 / 52.4 | element 5 |
| 9 | 1.307 | 0.2917 | 1.84666 / 23.9 | element 6 |
| 10 | -383.302 | d10 | air |  |
| 11 | infinity | 0.2188 | air | stop |
| 12 | 4.584 | 0.5 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -4.266 | d13 | air | asphere |
| 14 | 2.647 | 0.1458 | 1.84666 / 23.9 | element 8 |
| 15 | 1.24 | 0.0027 | air |  |
| 16 | 1.261 | 0.875 | 1.58313 / 59.4 | element 9 |
| 17 | -2.679 | 0.8333 | air | asphere |
| 18 | infinity | 0.8333 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -8.021E-02 | 1.869E-02 | -2.128E-02 |
| 13 | 0 | -5.746E-02 | 0 | 0 |
| 17 | 0 | 6.837E-03 | 1.595E-02 | -4.367E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
