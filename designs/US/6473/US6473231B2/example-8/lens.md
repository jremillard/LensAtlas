# Zoom lens, 15 elements, 1 to 11.79 mm, f/1.65 to 2.8

- lens: US6473231B2/example-8
- source: US6473231B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.79
- f_number: 1.65 to 2.8
- half_field_deg: 29.95 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
image stabilizing function". It has 15 elements and 3 aspheric surfaces. The focal length is 1 to
11.79 mm at f/1.65 to 2.8, with a half field of 29.95 to 2.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 29.95 | 0.17 | 4.88 | 1.98 | 1.029803 |
| 2 | 5.36 | not given | not given | 3.71 | 1.35 | 1.14 | 1.864727 |
| 3 | 11.79 | 2.8 | 2.8 | 4.7 | 0.35 | 1.89 | 1.123571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.374 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 5.695 | 1.27 | 1.603112 / 60.6 | element 2 |
| 3 | -180.598 | 0.04 | air |  |
| 4 | 5.778 | 0.78 | 1.696797 / 55.5 | element 3 |
| 5 | 19.516 | d5 | air |  |
| 6 | 8.548 | 0.19 | 1.882997 / 40.8 | element 4 |
| 7 | 1.552 | 0.7 | air |  |
| 8 | -3.274 | 0.14 | 1.834807 / 42.7 | element 5 |
| 9 | -29.337 | 0.11 | air |  |
| 10 | 2.61 | 0.58 | 1.84666 / 23.8 | element 6 |
| 11 | -5.401 | 0.05 | air |  |
| 12 | -3.527 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 3.752 | d13 | air |  |
| 14 | infinity | 0.71 | air | stop |
| 15 | -3.173 | 0.28 | 1.6779 / 55.3 | element 8, asphere |
| 16 | -6.447 | 0.44 | air |  |
| 17 | 9.216 | 0.16 | 1.846659 / 23.8 | element 9 |
| 18 | 5.554 | 0.64 | 1.6779 / 55.3 | element 10 |
| 19 | -7.524 | 0.35 | air | asphere |
| 20 | -61.514 | 0.16 | 1.603112 / 60.7 | element 11 |
| 21 | 3.578 | 0.47 | 1.60342 / 38 | element 12 |
| 22 | -329.776 | d22 | air |  |
| 23 | 4.655 | 0.64 | 1.583126 / 59.4 | element 13, asphere |
| 24 | -12.477 | 0.04 | air |  |
| 25 | 5.495 | 0.19 | 1.84666 / 23.8 | element 14 |
| 26 | 2.569 | 1.04 | 1.48749 / 70.2 | element 15 |
| 27 | -7.822 | 0.47 | air |  |
| 28 | infinity | 0.33 | 1.51633 / 64.2 |  |
| 29 | infinity | 0.33 | 1.55232 / 63.4 |  |
| 30 | infinity | 0.18 | 1.55671 / 58.6 |  |
| 31 | infinity | 3.29 | 1.58913 / 61.2 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0.496648 | 5.80929E-04 | 6.64646E-05 | 0 |
| 19 | 14.0724 | 5.4961E-03 | 3.0833E-04 | 3.36288E-04 |
| 23 | -0.476698 | -2.61764E-03 | 1.3279E-04 | -4.95738E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 5.36 | mm | 0.0214 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 11.79 | mm | 0.0472 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 5.3851). The
  printed spaces are rounded, and the values change quickly with them.
