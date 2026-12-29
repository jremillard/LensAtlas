# Zoom lens, 8 elements, 28.7 to 81.5 mm, f/4.6 to 10.1

- lens: US6493142B1/example-8
- source: US6493142B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 81.5
- f_number: 4.6 to 10.1
- half_field_deg: 31.1 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 8 elements and one aspheric surface. The focal length is 28.7 to 81.5 mm at f/4.6 to
10.1, with a half field of 31.1 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d16 |
|---|---|---|---|---|---|
| 1 | 28.7 | 4.6 | 31.1 | 10.73 | 5.874319 |
| 2 | 58.09 | not given | not given | 3.12 | 32.829889 |
| 3 | 81.5 | 10.1 | 12 | 0.99 | 54.26312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.307 | 1.57 | 1.658441 / 50.9 | element 1 |
| 2 | 50.054 | 0.75 | air |  |
| 3 | -16.405 | 1.5 | 1.772499 / 49.6 | element 2 |
| 4 | 16.091 | 0.44 | air |  |
| 5 | 58.082 | 2.63 | 1.518229 / 59 | element 3 |
| 6 | -14.069 | 0.2 | air |  |
| 7 | 25.215 | 1 | 1.834 / 37.2 | element 4 |
| 8 | 14.519 | 2.02 | 1.563839 / 60.7 | element 5 |
| 9 | 279.914 | 1.08 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 133.088 | 2.2 | 1.48749 / 70.2 | element 6 |
| 12 | -12.536 | d12 | air |  |
| 13 | -92.884 | 2.34 | 1.58306 / 30.2 | element 7, asphere |
| 14 | -50.55 | 5.14 | air |  |
| 15 | -9.876 | 1.2 | 1.696797 / 55.5 | element 8 |
| 16 | -52.645 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 6.86249E-05 | 7.80002E-07 | -3.17809E-09 | 2.64442E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 58.09 | mm | 0.232 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 81.5 | mm | 0.326 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
