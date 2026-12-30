# Zoom lens, 11 elements, 6.3 to 30 mm, f/3.45 to 5.12

- lens: US7154680B2/example-1
- source: US7154680B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 30
- f_number: 3.45 to 5.12
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging system using
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 6.3 to 30 mm at f/3.45 to
5.12. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.3 | 3.45 | not given | 0.8 | 12.16 | 6.29 | 0.8 | 7.91 |
| 2 | 16 | 3.5 | not given | 9.79 | 3.17 | 4.81 | 2.28 | 7.91 |
| 3 | 30 | 5.12 | not given | 12.48 | 0.5 | 0.6 | 2.29 | 12.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.57 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 11 | 1.81 | air | asphere |
| 3 | infinity | 10 | 1.72916 / 54.68 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 30.91 | 1.72 | 1.72916 / 54.68 | element 2 |
| 6 | -14.405 | d6 | air |  |
| 7 | -26.16 | 0.8 | 1.788 / 47.37 | element 3 |
| 8 | 14.011 | 0.63 | air |  |
| 9 | 457.967 | 0.8 | 1.788 / 47.37 | element 4 |
| 10 | 6.65 | 1.24 | 1.84666 / 23.78 | element 5 |
| 11 | 16.769 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 12.661 | 1.05 | 1.60342 / 38.03 | element 6 |
| 14 | 167.903 | d14 | air |  |
| 15 | 7.883 | 2.1 | 1.497 / 81.54 | element 7 |
| 16 | 418.441 | 0.1 | air |  |
| 17 | 24.648 | 2.37 | 1.48749 / 70.23 | element 8, asphere |
| 18 | -6.463 | 0.8 | 1.80518 / 25.42 | element 9 |
| 19 | -8.662 | d19 | air |  |
| 20 | -66.837 | 0.8 | 1.801 / 34.97 | element 10 |
| 21 | 5.161 | 1.43 | 1.497 / 81.54 | element 11 |
| 22 | 13.36 | d22 | air |  |
| 23 | infinity | 1.53 | 1.68893 / 31.07 |  |
| 24 | infinity | 1 | air |  |
| 25 | infinity | 0.69 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.92 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.931 | 5.9171E-05 | 2.90815E-06 | -1.08556E-07 | 2.24559E-09 |
| 17 | -29.246 | -5.70286E-04 | -1.28534E-05 | 2.15879E-07 | 2.23253E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
