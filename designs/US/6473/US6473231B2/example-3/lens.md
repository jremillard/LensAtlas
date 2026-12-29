# Zoom lens, 11 elements, 1 to 9.76 mm, f/1.85 to 2.44

- lens: US6473231B2/example-3
- source: US6473231B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.76
- f_number: 1.85 to 2.44
- half_field_deg: 30.25 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
image stabilizing function". It has 11 elements and 3 aspheric surfaces. The focal length is 1 to
9.76 mm at f/1.85 to 2.44, with a half field of 30.25 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.25 | 0.15 | 2.74 | 1.64 | 0.190761 |
| 2 | 4.47 | not given | not given | 2.13 | 0.75 | 0.81 | 1.020071 |
| 3 | 9.76 | 2.44 | 3.4 | 2.69 | 0.19 | 1.63 | 0.198947 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.534 | 0.18 | 1.84666 / 23.8 | element 1 |
| 2 | 4.112 | 1.21 | 1.71299 / 53.8 | element 2 |
| 3 | -16.831 | 0.04 | air |  |
| 4 | 3.173 | 0.6 | 1.77249 / 49.6 | element 3 |
| 5 | 6.78 | d5 | air |  |
| 6 | 4.37 | 0.14 | 1.8348 / 42.7 | element 4 |
| 7 | 1.013 | 0.57 | air |  |
| 8 | -1.234 | 0.12 | 1.69679 / 55.5 | element 5 |
| 9 | 1.525 | 0.44 | 1.84666 / 23.8 | element 6 |
| 10 | -11.259 | d10 | air |  |
| 11 | infinity | 0.33 | air | stop |
| 12 | 1.649 | 0.76 | 1.6779 / 55.3 | element 7, asphere |
| 13 | -13.084 | 0.04 | air |  |
| 14 | 2.28 | 0.14 | 1.84666 / 23.8 | element 8 |
| 15 | 1.243 | 0.18 | air | asphere |
| 16 | 2.016 | 0.4 | 1.58312 / 59.4 | element 9 |
| 17 | 4.117 | d17 | air |  |
| 18 | 2.391 | 0.64 | 1.58913 / 61.2 | element 10, asphere |
| 19 | -1.763 | 0.12 | 1.84666 / 23.8 | element 11 |
| 20 | -3.732 | 0.6 | air |  |
| 21 | infinity | 0.88 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -3.24 | 6.578E-02 | -1.729E-02 | -8.774E-04 | 1.601E-03 |
| 15 | 0.1204 | -2.688E-03 | 1.003E-02 | -2.891E-02 | 0 |
| 18 | -3.069 | 2.134E-02 | -4.773E-03 | 1.123E-02 | -4.209E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 4.47 | mm | 0.0179 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 9.76 | mm | 0.039 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
