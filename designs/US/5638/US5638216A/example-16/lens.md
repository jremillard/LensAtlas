# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.8 to 2

- lens: US5638216A/example-16
- source: US5638216A
- example: Example 16, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.8 to 2
- half_field_deg: 31.6 to 4.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 7.6 mm at f/1.8 to 2, with a half field of 31.6 to 4.65 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 31.6 | 0.16 | 2.57 | 0.96 | 1.25 | 0.343904 |
| 2 | 2.93 | not given | not given | 1.61 | 1.12 | 0.49 | 1.72 | 0.345921 |
| 3 | 7.6 | 2 | 4.65 | 2.46 | 0.27 | 0.96 | 1.25 | 0.356249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.7015 | 0.2692 | 1.84666 / 23.8 | element 1 |
| 2 | 3.8647 | 1.2885 | 1.60311 / 60.7 | element 2 |
| 3 | -115.3846 | 0.0385 | air |  |
| 4 | 3.0533 | 0.6538 | 1.6968 / 55.5 | element 3 |
| 5 | 7.7511 | d5 | air |  |
| 6 | 11.2059 | 0.0926 | 1.7725 / 49.6 | element 4 |
| 7 | 1.0798 | 0.5128 | air |  |
| 8 | -3.0897 | 0.0926 | 1.6968 / 55.5 | element 5 |
| 9 | 1.6229 | 0.2115 | air |  |
| 10 | 2.0052 | 0.2885 | 1.84666 / 23.8 | element 6 |
| 11 | 6.913 | d11 | air |  |
| 12 | infinity | 0.2115 | air | stop |
| 13 | 2.8817 | 0.4808 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -5.2215 | d14 | air |  |
| 15 | 2.7961 | 0.0926 | 1.84666 / 23.8 | element 8 |
| 16 | 1.3276 | 0.0597 | air |  |
| 17 | 1.5395 | 0.7692 | 1.58313 / 59.4 | element 9 |
| 18 | -2.3654 | d18 | air | asphere |
| 19 | infinity | 1.0192 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 3.3764 | -4.1581E-02 | -2.8497E-03 | -1.7508E-02 | 7.3576E-03 |
| 18 | -1.0264 | -1.0878E-02 | -2.4844E-03 | -2.4351E-02 | 1.6656E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 2.93 | mm | 0.0117 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
