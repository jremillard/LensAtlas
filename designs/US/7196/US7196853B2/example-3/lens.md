# Zoom lens, 18 elements, 17.5 to 82.42 mm, f/3.6 to 5.33

- lens: US7196853B2/example-3
- source: US7196853B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 82.42
- f_number: 3.6 to 5.33
- half_field_deg: 37.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 18 elements and 2 aspheric surfaces. The focal length is 17.5 to 82.42 mm
at f/3.6 to 5.33, with a half field of 37.9 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 | d21 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 3.6 | 37.9 | 2.3 | 16.63 | 1.26 | 0.95 | 9.74 | 35.602621 |
| 2 | 37.98 | not given | not given | 17.08 | 7.65 | 1.78 | 4.86 | 5.3 | 41.55783 |
| 3 | 82.42 | 5.33 | 9.4 | 30.08 | 1.02 | 1.91 | 7.24 | 2.79 | 47.939626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.472 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 44.66 | 6.9 | 1.772499 / 49.6 | element 2 |
| 3 | 326.415 | 0.12 | air |  |
| 4 | 47.86 | 4.6 | 1.733997 / 51.5 | element 3 |
| 5 | 142.923 | d5 | air |  |
| 6 | 70.21 | 0.05 | 1.52421 / 51.4 | element 4, asphere |
| 7 | 75.152 | 1.2 | 1.772499 / 49.6 | element 5 |
| 8 | 10.804 | 5.83 | air |  |
| 9 | -55.33 | 1 | 1.834807 / 42.7 | element 6 |
| 10 | 34.736 | 0.13 | air |  |
| 11 | 17.972 | 5 | 1.740769 / 27.8 | element 7 |
| 12 | -29.277 | 0.25 | air |  |
| 13 | -25.299 | 1 | 1.696797 / 55.5 | element 8 |
| 14 | 54.622 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 34.064 | 0.9 | 1.834807 / 42.7 | element 9 |
| 17 | 13.35 | 3.4 | 1.48749 / 70.2 | element 10 |
| 18 | -40.663 | d18 | air |  |
| 19 | 23.587 | 3.8 | 1.48749 / 70.2 | element 11 |
| 20 | -16.337 | 1 | 1.84666 / 23.9 | element 12 |
| 21 | -20.944 | d21 | air |  |
| 22 | -47.291 | 2 | 1.84666 / 23.9 | element 13 |
| 23 | -17.174 | 0.8 | 1.72342 / 38 | element 14 |
| 24 | 442.332 | 3.62 | air |  |
| 25 | -28.511 | 1 | 1.58913 / 61.1 | element 15 |
| 26 | 56.357 | d26 | air |  |
| 27 | 126.327 | 6 | 1.583126 / 59.4 | element 16 |
| 28 | -25.957 | 0.15 | air | asphere |
| 29 | 76.9 | 7.5 | 1.496999 / 81.5 | element 17 |
| 30 | -23.481 | 1.67 | air |  |
| 31 | -21.73 | 1.5 | 1.84666 / 23.9 | element 18 |
| 32 | -46.529 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.9605 | 1.6239E-06 | -5.85504E-08 | 3.35453E-10 | -6.60788E-13 |
| 28 | -0.00114685 | 4.41597E-06 | 7.68703E-09 | 2.06119E-12 | 2.40854E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 37.98 | mm | 0.152 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 82.42 | mm | 0.33 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
