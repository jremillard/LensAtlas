# Zoom lens, 14 elements, 1 to 15.41 mm, f/1.65 to 2.65

- lens: US6226130B1/example-10
- source: US6226130B1
- example: Example 10, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.41
- f_number: 1.65 to 2.65
- half_field_deg: 27.95 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and 2 aspheric
surfaces. The focal length is 1 to 15.41 mm at f/1.65 to 2.65, with a half field of 27.95 to 2
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.17 | 6.89 | 3.53 | 0.2656267 |
| 2 | 7.25 | not given | not given | 5.71 | 1.35 | 2.55 | 1.247707 |
| 3 | 15.41 | 2.65 | 2 | 6.76 | 0.3 | 3.5 | 0.311793 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.679 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.315 | 0.94 | 1.603112 / 60.7 | element 2 |
| 3 | -59.942 | 0.04 | air |  |
| 4 | 6.825 | 0.58 | 1.696797 / 55.5 | element 3 |
| 5 | 20.017 | d5 | air |  |
| 6 | 14.839 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.57 | 0.56 | air |  |
| 8 | -5.096 | 0.14 | 1.882997 / 40.8 | element 5 |
| 9 | 7.898 | 0.11 | air |  |
| 10 | 3.394 | 0.55 | 1.84666 / 23.8 | element 6 |
| 11 | -5.13 | 0.02 | air |  |
| 12 | -4.356 | 0.14 | 1.772499 / 49.6 | element 7 |
| 13 | 51.492 | d13 | air |  |
| 14 | infinity | 0.45 | air | stop |
| 15 | -14.996 | 0.18 | 1.804 / 46.6 | element 8 |
| 16 | 4.405 | 0.3 | air |  |
| 17 | -13.173 | 0.35 | 1.60342 / 38 | element 9 |
| 18 | -6.245 | 0.03 | air |  |
| 19 | 4.034 | 1.08 | 1.583126 / 59.4 | element 10, asphere |
| 20 | -3.337 | 0.18 | 1.696797 / 55.5 | element 11 |
| 21 | -5.032 | d21 | air |  |
| 22 | 3.666 | 0.71 | 1.48749 / 70.2 | element 12 |
| 23 | -51.198 | 0.09 | air |  |
| 24 | -9.824 | 0.18 | 1.84666 / 23.8 | element 13 |
| 25 | 13.203 | 0.62 | 1.48749 / 70.2 | element 14 |
| 26 | -3.269 | 0.35 | air | asphere |
| 27 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 28 | infinity | 0.71 | air |  |
| 29 | infinity | 0.14 | 1.55 / 60 |  |
| 30 | infinity | 0.28 | 1.52 / 69 |  |
| 31 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 32 | infinity | 0.1 | 1.55 / 60 |  |
| 33 | infinity | 0.14 | 1.51633 / 64.2 |  |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0.2178 | -2.194E-03 | -2.367E-04 | 4.52E-05 | -8.647E-06 |
| 26 | -4.68 | -5.845E-03 | 1.788E-03 | -2.926E-04 | 3.446E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 7.25 | mm | 0.029 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 15.41 | mm | 0.0616 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 15.3194). The
  printed spaces are rounded, and the values change quickly with them.
