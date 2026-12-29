# Zoom lens, 8 elements, 5.64 to 16.51 mm

- lens: US6862143B2/example-11
- source: US6862143B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.64 to 16.51
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 5.64 to 16.51 mm. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.64 | not given | not given | 18.32 | 3.11 | 4.42 | 1.188269 |
| 2 | 10.99 | not given | not given | 6.1 | 9.75 | 4.42 | 1.18183 |
| 3 | 16.51 | not given | not given | 2.69 | 18.27 | 2.54 | 1.168294 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.481 | 1.3 | 1.80238 / 40.7 | element 1 |
| 2 | 5.435 | 1.83 | air | asphere |
| 3 | 9.697 | 2.2 | 1.84666 / 23.9 | element 2 |
| 4 | 34.098 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 4.588 | 2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | 13.399 | 0.6 | 1.69895 / 30.1 | element 4 |
| 8 | 3.929 | 0.66 | air |  |
| 9 | 11.757 | 0.6 | 1.84666 / 23.9 | element 5 |
| 10 | 7.899 | 1.7 | 1.60311 / 60.6 | element 6 |
| 11 | -20.079 | d11 | air |  |
| 12 | 25.476 | 0.5 | 1.60342 / 38 | element 7 |
| 13 | 24.901 | 1.6 | 1.497 / 81.5 | element 8 |
| 14 | -25.962 | d14 | air |  |
| 15 | infinity | 2.8 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.28361 | 1.2316E-03 | -2.40093E-05 | 8.92996E-07 | -2.78071E-08 | 3.81774E-10 |
| 6 | -0.127107 | -2.62331E-04 | -8.61678E-06 | 1.99209E-07 | -3.78975E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.64 | mm | 0.0226 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 10.99 | mm | 0.044 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 16.51 | mm | 0.066 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
