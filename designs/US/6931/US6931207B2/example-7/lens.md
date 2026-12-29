# Zoom lens, 14 elements, 1 to 6.72 mm, f/2.45 to 3.61

- lens: US6931207B2/example-7
- source: US6931207B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6.72
- f_number: 2.45 to 3.61
- half_field_deg: 37.1 to 6.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera having the same".
It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 6.72 mm at f/2.45 to 3.61, with
a half field of 37.1 to 6.4 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.45 | 37.1 | 0.2 | 2.85 | 0.44 | 1.136077 |
| 2 | 2.14 | not given | not given | 1.95 | 1.48 | 1.74 | 1.197312 |
| 3 | 6.72 | 3.61 | 6.4 | 4.5 | 0.51 | 3.67 | 0.8688293 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.284 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 5.299 | 0.72 | 1.603112 / 60.6 | element 2 |
| 3 | 57.734 | 0.03 | air |  |
| 4 | 6.373 | 0.43 | 1.603112 / 60.6 | element 3 |
| 5 | 22.15 | d5 | air |  |
| 6 | 8.435 | 0.15 | 1.772499 / 49.6 | element 4 |
| 7 | 1.29 | 0.65 | air |  |
| 8 | -6.665 | 0.12 | 1.712995 / 53.9 | element 5 |
| 9 | 2.549 | 0.2 | air |  |
| 10 | 4.066 | 0.43 | 1.84666 / 23.9 | element 6, asphere |
| 11 | -3.351 | 0.06 | air | asphere |
| 12 | -2.205 | 0.12 | 1.88299 / 40.8 | element 7 |
| 13 | -6.318 | d13 | air |  |
| 14 | infinity | 0.11 | air | stop |
| 15 | 1.472 | 0.54 | 1.7433 / 49.3 | element 8, asphere |
| 16 | 42.174 | 0.54 | 1.698947 / 30.1 | element 9 |
| 17 | 1.38 | 0.15 | air |  |
| 18 | 4.552 | 0.11 | 1.60342 / 38 | element 10 |
| 19 | 1.606 | 0.62 | 1.455999 / 90.3 | element 11 |
| 20 | -3.059 | 0.27 | air |  |
| 21 | 2.754 | 0.35 | 1.43387 / 95.1 | element 12 |
| 22 | 26.997 | d22 | air |  |
| 23 | 2.789 | 0.38 | 1.696797 / 55.5 | element 13 |
| 24 | -14.208 | 0.12 | 1.72825 / 28.5 | element 14 |
| 25 | 17.535 | 0.27 | air |  |
| 26 | infinity | 0.32 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 7.8493 | 6.56602E-03 | 2.69281E-03 | -3.5425E-02 | 1.33648E-02 |
| 11 | -1.19232 | -7.92173E-03 | 8.07633E-03 | -4.31266E-02 | 2.39379E-02 |
| 15 | -0.468634 | -7.78692E-03 | 7.48254E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 2.14 | mm | 0.00856 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 6.72 | mm | 0.0269 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
