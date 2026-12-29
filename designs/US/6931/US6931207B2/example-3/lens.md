# Zoom lens, 14 elements, 1 to 7.8 mm, f/2.47 to 3.96

- lens: US6931207B2/example-3
- source: US6931207B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.8
- f_number: 2.47 to 3.96
- half_field_deg: 37.05 to 5.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera having the same".
It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 7.8 mm at f/2.47 to 3.96, with
a half field of 37.05 to 5.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.47 | 37.05 | 0.13 | 2.94 | 0.32 | 1.148104 |
| 2 | 2.56 | not given | not given | 1.93 | 0.98 | 1.9 | 1.34999 |
| 3 | 7.8 | 3.96 | 5.55 | 4.43 | 0.12 | 4 | 0.7915871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.961 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 5.891 | 0.69 | 1.603112 / 60.6 | element 2 |
| 3 | 92.37 | 0.03 | air |  |
| 4 | 5.125 | 0.49 | 1.496999 / 81.5 | element 3 |
| 5 | 16.053 | d5 | air |  |
| 6 | 7.039 | 0.15 | 1.772499 / 49.6 | element 4 |
| 7 | 1.272 | 0.62 | air |  |
| 8 | -30.079 | 0.12 | 1.719995 / 50.2 | element 5 |
| 9 | 2.303 | 0.13 | air |  |
| 10 | 4.119 | 0.43 | 1.8331 / 23.9 | element 6, asphere |
| 11 | -3.544 | 0.08 | air | asphere |
| 12 | -1.879 | 0.11 | 1.804 / 46.6 | element 7 |
| 13 | -4.765 | d13 | air |  |
| 14 | infinity | 0.11 | air | stop |
| 15 | 1.436 | 0.54 | 1.7433 / 49.3 | element 8, asphere |
| 16 | 7.412 | 0.39 | 1.60342 / 38 | element 9 |
| 17 | 1.298 | 0.19 | air |  |
| 18 | 8.642 | 0.11 | 1.761821 / 26.5 | element 10 |
| 19 | 1.722 | 0.49 | 1.603112 / 60.6 | element 11 |
| 20 | -5.108 | 0.4 | air |  |
| 21 | 3.197 | 0.47 | 1.43387 / 95.1 | element 12 |
| 22 | -5.439 | d22 | air |  |
| 23 | 3.081 | 0.4 | 1.804 / 46.6 | element 13 |
| 24 | -11.224 | 0.13 | 1.761821 / 26.5 | element 14 |
| 25 | 8.659 | 0.27 | air |  |
| 26 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 11.2024 | -5.81964E-03 | -2.24651E-02 | 6.23755E-03 | -3.89114E-02 |
| 11 | 5.2862 | -7.3713E-03 | 1.85877E-03 | -3.94514E-02 | 6.11034E-03 |
| 15 | -0.370683 | -1.24747E-02 | 3.21885E-03 | -8.05549E-04 | -3.79733E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.56 | mm | 0.0102 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 7.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
