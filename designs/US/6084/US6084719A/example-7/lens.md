# Zoom projection lens, 10 elements, 24.34 to 25.75 mm

- lens: US6084719A/example-7
- source: US6084719A
- example: Example 7, in text.md
- type: zoom projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.34 to 25.75
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Projection lens". It has 10
elements and one aspheric surface. The focal length is 24.34 to 25.75 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d22 |
|---|---|---|---|---|---|---|
| 1 | 24.34 | not given | not given | 42.27 | 1 | 20.804973 |
| 2 | 25.75 | not given | not given | 39.12 | 4.14 | 20.705242 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54 | 4.5 | 1.49377 / 57.1 | element 1 |
| 2 | 32.5 | 7.93 | air | asphere |
| 3 | 51.819 | 4.4 | 1.7357 / 44.4 | element 2 |
| 4 | 28.961 | 6.82 | air |  |
| 5 | 46.833 | 3.5 | 1.51793 / 64.2 | element 3 |
| 6 | 30.561 | d6 | air |  |
| 7 | 46.08 | 5.17 | 1.82565 / 30.2 | element 4 |
| 8 | -274.595 | 0.1 | air |  |
| 9 | infinity | 18.11 | air | stop |
| 10 | -41 | 2.6 | 1.81419 / 25.9 | element 5 |
| 11 | 42.095 | 13.07 | 1.54858 / 62.1 | element 6 |
| 12 | -42.735 | 0.1 | air |  |
| 13 | 144.501 | 10.78 | 1.62556 / 58.2 | element 7 |
| 14 | -72.394 | d14 | air |  |
| 15 | 107.729 | 5.53 | 1.69799 / 55.5 | element 8 |
| 16 | -454.73 | 7.25 | air |  |
| 17 | -41.973 | 3 | 1.8125 / 25.4 | element 9 |
| 18 | -95.146 | 0.2 | air |  |
| 19 | 82.955 | 11.97 | 1.69372 / 55.7 | element 10 |
| 20 | -138.603 | 3 | air |  |
| 21 | infinity | 5.6 | 1.492 / 58.6 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.725606 | 3.8441E-07 | -1.38715E-09 | 1.95979E-14 | -5.78715E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.34 | mm | 0.0974 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 25.75 | mm | 0.103 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
