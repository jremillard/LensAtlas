# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to -2.65

- lens: US5363242A/example-5
- source: US5363242A
- example: Example 5, in text.md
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
| 1 | 1 | 1.85 | 27 | 0.2 | 2.5 | 1.110387 |
| 2 | 7.6 | -2.65 | not given | 2.49 | 0.21 | 1.114505 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.765 | 0.1562 | 1.80518 / 25.4 | element 1 |
| 2 | 2.765 | 0.5625 | 1.60311 / 60.7 | element 2 |
| 3 | 30.627 | 0.0417 | air |  |
| 4 | 2.864 | 0.4167 | 1.7725 / 49.6 | element 3 |
| 5 | 8.578 | d5 | air |  |
| 6 | 4.004 | 0.125 | 1.883 / 40.8 | element 4 |
| 7 | 0.767 | 0.4543 | air |  |
| 8 | -1.421 | 0.125 | 1.51742 / 52.4 | element 5 |
| 9 | 1.221 | 0.2917 | 1.84666 / 23.9 | element 6 |
| 10 | 44.58 | d10 | air |  |
| 11 | infinity | 0.2188 | air | stop |
| 12 | 4.879 | 0.4792 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -3.472 | 1 | air |  |
| 14 | 2.982 | 0.1458 | 1.84666 / 23.9 | element 8 |
| 15 | 1.256 | 0.0103 | air |  |
| 16 | 1.304 | 0.875 | 1.58313 / 59.4 | element 9 |
| 17 | -2.467 | 0.8333 | air | asphere |
| 18 | infinity | 0.8333 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.383E-02 | 1.136E-02 | -1.621E-02 |
| 17 | 0 | -9.301E-03 | 1.022E-02 | -3.72E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
