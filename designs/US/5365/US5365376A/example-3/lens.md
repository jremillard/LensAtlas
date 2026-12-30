# Zoom lens, 6 elements, 36.2 to 101.52 mm, f/4.1 to 8.75

- lens: US5365376A/example-3
- source: US5365376A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.52
- f_number: 4.1 to 8.75
- half_field_deg: 30.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 36.2 to 101.52 mm at f/4.1 to 8.75, with a half field of 30.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d8 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.1 | 30.9 | 1 | 8.26 | 16.62 | 6.765423 |
| 2 | 63.84 | not given | not given | 1.17 | 8.09 | 7.1 | 32.439097 |
| 3 | 101.52 | 8.75 | 12 | 1.85 | 7.41 | 2.53 | 67.008635 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 1.5 | 1.713 / 53.8 | element 1 |
| 2 | 46.14 | d2 | air |  |
| 3 | 24.306 | 1.5 | 1.834 / 37.2 | element 2, asphere |
| 4 | 19.736 | d4 | air |  |
| 5 | 110.499 | 5 | 1.51633 / 64.2 | element 3 |
| 6 | -9.591 | 1.5 | 1.85026 / 32.3 | element 4 |
| 7 | -12.403 | 1 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | -66.429 | 3.5 | 1.56732 / 42.8 | element 5 |
| 10 | -25.943 | 4.69 | air | asphere |
| 11 | -13.927 | 1.7 | 1.6968 / 55.5 | element 6 |
| 12 | 258.899 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -4.19556E-05 | -2.69123E-07 | -1.14486E-09 | -1.06748E-11 |
| 7 | 0 | 1.21244E-05 | 3.43521E-08 | 0 | 0 |
| 10 | 0 | -3.33544E-05 | -5.37753E-08 | -4.17385E-10 | -6.26109E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 63.84 | mm | 0.255 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 101.52 | mm | 0.406 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
