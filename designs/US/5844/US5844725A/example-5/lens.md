# Zoom lens, 9 elements, 28.97 to 42.63 mm, f/5.6 to 8.6

- lens: US5844725A/example-5
- source: US5844725A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.97 to 42.63
- f_number: 5.6 to 8.6
- half_field_deg: 36.75 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 28.97 to 42.63 mm at f/5.6 to 8.6, with a half field of 36.75 to 17.65
degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 28.97 | 5.6 | 36.75 | 12.02 | 6.327711 |
| 2 | 33.84 | not given | not given | 9.69 | 11.220521 |
| 3 | 68 | not given | not given | 2.74 | 45.467893 |
| 4 | 42.63 | 8.6 | 17.65 | 6.84 | 20.025774 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.61 | 1.5 | 1.6727 / 32.1 | element 1 |
| 2 | 92.81 | 1.46 | air |  |
| 3 | -15.82 | 1.42 | 1.6779 / 55.3 | element 2 |
| 4 | 26.99 | 0.49 | air |  |
| 5 | 24.53 | 3.68 | 1.58313 / 59.4 | element 3, asphere |
| 6 | -11 | 0.3 | air |  |
| 7 | -10.8 | 1.02 | 1.65844 / 50.9 | element 4 |
| 8 | -19.77 | 0.72 | air |  |
| 9 | 39.16 | 0.89 | 1.84666 / 23.8 | element 5 |
| 10 | 20.94 | 3.47 | 1.51633 / 64.2 | element 6 |
| 11 | -12.91 | 0.64 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -27.35 | 3.64 | 1.64769 / 33.8 | element 7 |
| 14 | -12.69 | 2.05 | air |  |
| 15 | -10.38 | 1.2 | 1.6691 / 55.4 | element 8, asphere |
| 16 | -18.04 | 1.72 | air |  |
| 17 | -13.27 | 1.3 | 1.7725 / 49.6 | element 9 |
| 18 | -92.35 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.373E-04 | -1.032E-06 | 0 | 0 |
| 15 | 0 | 4.257E-05 | 3.731E-07 | -3.608E-09 | 1.056E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 33.84 | mm | 0.135 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 5 in text.md |
| f_4 | focal length | position 4 | 42.63 | mm | 0.171 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
