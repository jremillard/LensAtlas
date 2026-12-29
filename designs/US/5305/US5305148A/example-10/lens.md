# Zoom lens, 3 elements, 36.2 to 67.74 mm, f/3.6 to 7

- lens: US5305148A/example-10
- source: US5305148A
- example: Example 10, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.2 to 67.74
- f_number: 3.6 to 7
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact varifocal lens". It has 3 elements
and 3 aspheric surfaces. The focal length is 36.2 to 67.74 mm at f/3.6 to 7, with a half field of
30.85 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.6 | 30.85 | 5.71 | 25.48 | 5.497312 |
| 2 | 67.74 | 7 | not given | 6.29 | 14.85 | 36.238669 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.42 | 1.6 | 1.80518 / 25.4 | element 1, asphere |
| 2 | 20.31 | d2 | air |  |
| 3 | 238.31 | 3 | 1.49831 / 65 | element 2 |
| 4 | -11.57 | 1 | air | asphere |
| 5 | infinity | d5 | air | stop |
| 6 | -15.98 | 1.7 | 1.72916 / 54.7 | element 3, asphere |
| 7 | -79.26 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.07E-04 | -5.08E-07 | -1.57E-08 |
| 4 | 0 | -1.51E-05 | -9.39E-08 | 0 |
| 6 | 0 | -2.12E-06 | -3.53E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 67.74 | mm | 0.271 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
