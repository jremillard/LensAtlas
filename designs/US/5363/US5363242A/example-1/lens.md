# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to -2.65

- lens: US5363242A/example-1
- source: US5363242A
- example: Example 1, in text.md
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
elements and 2 aspheric surfaces. The focal length is 1 to 7.6 mm at f/1.85 to -2.65, with a half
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 27 | 0.2 | 2.48 | 1.116855 |
| 2 | 7.6 | -2.65 | not given | 2.5 | 0.19 | 1.102826 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.459 | 0.1562 | 1.80518 / 25.4 | element 1 |
| 2 | 2.944 | 0.5833 | 1.60311 / 60.7 | element 2 |
| 3 | 102.805 | 0.0417 | air |  |
| 4 | 2.902 | 0.4167 | 1.7725 / 49.6 | element 3 |
| 5 | 8.598 | d5 | air |  |
| 6 | 3.909 | 0.125 | 1.883 / 40.8 | element 4 |
| 7 | 0.785 | 0.4631 | air |  |
| 8 | -1.308 | 0.125 | 1.51742 / 52.4 | element 5 |
| 9 | 1.293 | 0.2917 | 1.84666 / 23.9 | element 6 |
| 10 | -330.564 | d10 | air |  |
| 11 | infinity | 0.2188 | air | stop |
| 12 | 4.197 | 0.5 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -4.143 | 1 | air |  |
| 14 | 2.905 | 0.1458 | 1.84666 / 23.9 | element 8 |
| 15 | 1.26 | 0.0099 | air |  |
| 16 | 1.303 | 0.875 | 1.58313 / 59.4 | element 9 |
| 17 | -2.464 | 0.8333 | air | asphere |
| 18 | infinity | 0.8333 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.395E-02 | 1.354E-02 | -1.668E-02 |
| 17 | 0 | -6.695E-03 | 1.326E-02 | -3.563E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
