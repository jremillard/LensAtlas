# Zoom lens, 11 elements, 4.3 to 41.97 mm, f/1.85 to 3

- lens: US6606202B2/example-5
- source: US6606202B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 41.97
- f_number: 1.85 to 3
- half_field_deg: 27.65 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 4.3 to 41.97 mm at f/1.85
to 3, with a half field of 27.65 to 3.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3 | 1.85 | 27.65 | 0.6 | 10.5 | 4.65 | 2.92 | 1.778352 |
| 2 | 10.23 | not given | not given | 5.55 | 5.55 | 2.11 | 5.45 | 1.782705 |
| 3 | 41.97 | 3 | 3.05 | 10.5 | 0.6 | 5.07 | 2.49 | 1.789041 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.695 | 1 | 1.84666 / 23.9 | element 1 |
| 2 | 14.698 | 4.7 | 1.6779 / 55.3 | element 2 |
| 3 | -80.893 | 0.17 | air |  |
| 4 | 11.465 | 2.21 | 1.58913 / 61.1 | element 3 |
| 5 | 24.815 | d5 | air |  |
| 6 | 23.515 | 0.5 | 1.883 / 40.8 | element 4 |
| 7 | 4.124 | 2 | air |  |
| 8 | -5.063 | 0.5 | 1.6968 / 55.5 | element 5 |
| 9 | 5.938 | 1.75 | 1.84666 / 23.9 | element 6 |
| 10 | -33.949 | d10 | air |  |
| 11 | 7.755 | 1.96 | 1.8061 / 40.7 | element 7, asphere |
| 12 | 199.841 | 0.9 | air |  |
| 13 | infinity | 0.9 | air | stop |
| 14 | 15.573 | 0.5 | 1.84666 / 23.9 | element 8 |
| 15 | 4.679 | 2.85 | 1.48749 / 70.2 | element 9 |
| 16 | 123.72 | d16 | air |  |
| 17 | 9.162 | 2.22 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -13.243 | 0.5 | 1.84666 / 23.9 | element 11 |
| 19 | -19.062 | d19 | air |  |
| 20 | infinity | 3.6 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.32915 | -1.5951E-04 | -4.6769E-07 | 6.9515E-09 | 1.3521E-10 |
| 17 | -1.0107 | -1.3575E-04 | -1.1488E-07 | 4.2422E-08 | 1.6307E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 10.23 | mm | 0.0409 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 41.97 | mm | 0.168 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
