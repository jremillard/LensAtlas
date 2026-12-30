# Zoom lens, 9 elements, 7.004 to 32.883 mm, f/3.65 to 5.82

- lens: US8390937B2/example-2
- source: US8390937B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.004 to 32.883
- f_number: 3.65 to 5.82
- half_field_deg: 31.85 to 6.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, imaging apparatus and method for
manufacturing zoom lens". It has 9 elements and 3 aspheric surfaces. The focal length is 7.004 to
32.883 mm at f/3.65 to 5.82, with a half field of 31.85 to 6.75 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d16 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.004 | 3.65 | 31.85 | 1.2 | 17.52768 | 4.71823 | 3.71992 | 0.616824 |
| 2 | 14 | 4.25 | 15.9 | 7.06161 | 8.65222 | 6.52061 | 5.21992 | 0.599752 |
| 3 | 32.88298 | 5.82 | 6.75 | 12.15828 | 2.0092 | 15.48467 | 4.21992 | 0.582564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.1719 | 0.9 | 1.92286 / 20.88 | element 1 |
| 2 | 15.1685 | 3.6 | 1.64 / 60.2 | element 2 |
| 3 | 273.417 | d3 | air |  |
| 4 | 149.2271 | 1 | 1.8061 / 40.88 | element 3 |
| 5 | 6.5113 | 2.7 | air | asphere |
| 6 | -31.6335 | 0.8 | 1.754998 / 52.32 | element 4 |
| 7 | 22.9924 | 0.2 | air |  |
| 8 | 12.5695 | 1.9 | 1.808095 / 22.76 | element 5 |
| 9 | 308.9382 | d9 | air |  |
| 10 | infinity | 1.5 | air |  |
| 11 | 9.5464 | 1.8619 | 1.58913 / 61.18 | element 6, asphere |
| 12 | -19.6098 | 0.2 | air |  |
| 13 | 6.596 | 2.6 | 1.496999 / 81.54 | element 7 |
| 14 | 16.0145 | 1 | 1.805181 / 25.42 | element 8 |
| 15 | 4.7467 | 1 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 10.6932 | 1.7 | 1.51633 / 64.06 | element 9, asphere |
| 18 | 66.4488 | d18 | air |  |
| 19 | infinity | 0.553 | 1.54437 / 70.51 |  |
| 20 | infinity | 0.513 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -3.3094 | 1.4873E-03 | -2.1007E-05 | 6.4445E-07 | -5.1019E-09 |
| 11 | -0.5221 | -2.0348E-04 | 7.5613E-06 | -1.4914E-06 | 9.9058E-08 |
| 17 | 3.6827 | -4.6916E-04 | -1.8056E-05 | 8.2481E-07 | -5.3667E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.004 | mm | 0.028 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.61701 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 32.88298 | mm | 0.132 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.583 | mm | 0.0164 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
