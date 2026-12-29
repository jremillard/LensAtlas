# Zoom lens, 10 elements, 1 to 11.79 mm, f/1.75 to 2

- lens: US5712733A/example-1
- source: US5712733A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.79
- f_number: 1.75 to 2
- half_field_deg: 31.4 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and one aspheric surface. The focal length is 1 to 11.79 mm at f/1.75 to 2, with a half
field of 31.4 to 2.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.75 | 31.4 | 0.25 | 5.07 | 1.35 | 1.437145 |
| 2 | 5.18 | not given | not given | 3.97 | 1.34 | 0.58 | 2.200248 |
| 3 | 11.79 | 2 | 2.95 | 5.02 | 0.29 | 1.29 | 1.502859 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.219 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 6.369 | 1.45 | 1.603112 / 60.7 | element 2 |
| 3 | -56.853 | 0.05 | air |  |
| 4 | 5.248 | 0.76 | 1.712995 / 53.8 | element 3 |
| 5 | 12.888 | d5 | air |  |
| 6 | 8.437 | 0.15 | 1.882997 / 40.8 | element 4 |
| 7 | 1.611 | 0.66 | air |  |
| 8 | -2.933 | 0.15 | 1.772499 / 49.6 | element 5 |
| 9 | 2.775 | 0.21 | air |  |
| 10 | 3.405 | 0.45 | 1.84666 / 23.8 | element 6 |
| 11 | -16.437 | d11 | air |  |
| 12 | infinity | 0.77 | air | stop |
| 13 | 3.368 | 0.95 | 1.603112 / 60.7 | element 7 |
| 14 | -6.882 | 0.14 | air |  |
| 15 | -2.678 | 0.25 | 1.804 / 46.6 | element 8 |
| 16 | -3.635 | d16 | air |  |
| 17 | 2.845 | 0.15 | 1.84666 / 23.8 | element 9 |
| 18 | 1.518 | 0.05 | air |  |
| 19 | 1.661 | 1 | 1.583126 / 59.4 | element 10 |
| 20 | -4.408 | 0.75 | air | asphere |
| 21 | infinity | 0.87 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | -2.665 | 2.204E-03 | -1.764E-02 | 1.281E-02 | -7.496E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 5.18 | mm | 0.0207 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 11.79 | mm | 0.0472 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
