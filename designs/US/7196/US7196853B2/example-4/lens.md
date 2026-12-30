# Zoom lens, 18 elements, 17.5 to 82.53 mm, f/4.23 to 4.97

- lens: US7196853B2/example-4
- source: US7196853B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 82.53
- f_number: 4.23 to 4.97
- half_field_deg: 37.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 18 elements and 2 aspheric surfaces. The focal length is 17.5 to 82.53 mm
at f/4.23 to 4.97, with a half field of 37.9 to 9.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 | d21 | d24 | d26 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.5 | 4.23 | 37.9 | 1.77 | 20.95 | 0.35 | 1.04 | 5.22 | 9.37 | 4.5 | 39.040458 |
| 2 | 38 | not given | not given | 17.41 | 9 | 1.17 | 4.91 | 5.66 | 4.96 | 3.62 | 48.316251 |
| 3 | 82.53 | 4.97 | 9.4 | 31.85 | 1.75 | 1.09 | 8.5 | 7.8 | 1.49 | 1.06 | 54.821176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.518 | 1.8 | 1.84666 / 23.9 | element 1 |
| 2 | 51.813 | 8 | 1.772499 / 49.6 | element 2 |
| 3 | 9506.708 | 0.12 | air |  |
| 4 | 44.487 | 4.9 | 1.733997 / 51.5 | element 3 |
| 5 | 102.758 | d5 | air |  |
| 6 | 184.157 | 0.05 | 1.52421 / 51.4 | element 4, asphere |
| 7 | 146.756 | 1.2 | 1.772499 / 49.6 | element 5 |
| 8 | 11.8 | 6.15 | air |  |
| 9 | -45.108 | 1 | 1.772499 / 49.6 | element 6 |
| 10 | 25.122 | 0.15 | air |  |
| 11 | 19.729 | 5.5 | 1.740769 / 27.8 | element 7 |
| 12 | -34.418 | 0.45 | air |  |
| 13 | -26.585 | 1 | 1.696797 / 55.5 | element 8 |
| 14 | -143.314 | d14 | air |  |
| 15 | infinity | 1.5 | air | stop |
| 16 | 33.319 | 0.8 | 1.834807 / 42.7 | element 9 |
| 17 | 15.866 | 3 | 1.48749 / 70.2 | element 10 |
| 18 | -65.808 | d18 | air |  |
| 19 | 27.123 | 3.5 | 1.48749 / 70.2 | element 11 |
| 20 | -20.578 | 1 | 1.84666 / 23.9 | element 12 |
| 21 | -27.671 | d21 | air |  |
| 22 | -52.058 | 2 | 1.84666 / 23.9 | element 13 |
| 23 | -17.339 | 0.8 | 1.72342 / 38 | element 14 |
| 24 | 85.236 | d24 | air |  |
| 25 | -19.866 | 1.2 | 1.51633 / 64.1 | element 15 |
| 26 | -42.697 | d26 | air |  |
| 27 | 448.765 | 4.3 | 1.583126 / 59.4 | element 16 |
| 28 | -26.937 | d28 | air | asphere |
| 29 | 148.541 | 5.6 | 1.496999 / 81.5 | element 17 |
| 30 | -23.052 | 0.5 | air |  |
| 31 | -20.241 | 1.5 | 1.84666 / 23.9 | element 18 |
| 32 | -36.595 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 5.52104 | 1.46962E-05 | -4.66433E-08 | 5.04968E-11 | 1.66734E-14 |
| 28 | 0.121651 | 1.08173E-06 | 2.59213E-08 | -2.40736E-10 | 2.72993E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 38 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 82.53 | mm | 0.33 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
