# Zoom lens, 10 elements, 1 to 9.71 mm, f/1.85 to 2.15

- lens: US5754346A/example-7
- source: US5754346A
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.71
- f_number: 1.85 to 2.15
- half_field_deg: 34.25 to 4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and one
aspheric surface. The focal length is 1 to 9.71 mm at f/1.85 to 2.15, with a half field of 34.25 to
4 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.25 | 0.17 | 3.36 | 1.25 | 0.947443 |
| 2 | 4.64 | not given | not given | 2.64 | 0.48 | 0.5 | 2.106859 |
| 3 | 9.71 | 2.15 | 4 | 3.7 | 0.21 | 0.94 | 0.883031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.512 | 0.25 | 1.84666 / 23.8 | element 1 |
| 2 | 5.541 | 0.19 | air |  |
| 3 | 6.717 | 0.83 | 1.6968 / 55.5 | element 2 |
| 4 | -37.942 | 0.04 | air |  |
| 5 | 4.019 | 0.83 | 1.6968 / 55.5 | element 3 |
| 6 | 17.09 | d6 | air |  |
| 7 | 13.331 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.153 | 0.57 | air |  |
| 9 | -2.72 | 0.15 | 1.72 / 50.3 | element 5 |
| 10 | 2.327 | 0.21 | air |  |
| 11 | 2.791 | 0.47 | 1.84666 / 23.8 | element 6 |
| 12 | -37.301 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 11.911 | 0.64 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -2.871 | d15 | air |  |
| 16 | 9.392 | 0.17 | 1.84666 / 23.8 | element 8 |
| 17 | 2.315 | 0.72 | 1.51633 / 64.2 | element 9 |
| 18 | -3.924 | 0.21 | air |  |
| 19 | -23.211 | 0.51 | 1.48749 / 70.2 | element 10 |
| 20 | -2.859 | 1.06 | air |  |
| 21 | infinity | 1.06 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0.00000000839784 | -1.92145E-02 | -5.20848E-04 | -1.2779E-04 | -1.84954E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 4.64 | mm | 0.0186 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 9.71 | mm | 0.0388 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
