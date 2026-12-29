# Zoom lens, 11 elements, 1 to 9.75 mm, f/1.85 to 2.25

- lens: US6606194B2/example-6
- source: US6606194B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.75
- f_number: 1.85 to 2.25
- half_field_deg: 30.25 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
image stabilizing function". It has 11 elements and 3 aspheric surfaces. The focal length is 1 to
9.75 mm at f/1.85 to 2.25, with a half field of 30.25 to 3.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.25 | 0.15 | 2.85 | 1.86 | 0.3035464 |
| 2 | 4.52 | not given | not given | 2.22 | 0.78 | 1.11 | 1.060006 |
| 3 | 9.75 | 2.25 | 3.4 | 2.8 | 0.19 | 1.89 | 0.3122319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.453 | 0.18 | 1.84666 / 23.8 | element 1 |
| 2 | 4.446 | 1.29 | 1.69679 / 55.5 | element 2 |
| 3 | -13.988 | 0.04 | air |  |
| 4 | 3.223 | 0.6 | 1.77249 / 49.6 | element 3 |
| 5 | 6.152 | d5 | air |  |
| 6 | 5.79 | 0.14 | 1.88299 / 40.8 | element 4 |
| 7 | 1.116 | 0.53 | air |  |
| 8 | -1.274 | 0.12 | 1.6935 / 53.2 | element 5 |
| 9 | 1.679 | 0.44 | 1.84666 / 23.8 | element 6 |
| 10 | -8.414 | d10 | air |  |
| 11 | 3.966 | 0.29 | 1.6691 / 55.4 | element 7, asphere |
| 12 | 23.81 | 0.24 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 1.637 | 0.45 | 1.58312 / 59.4 | element 8, asphere |
| 15 | -14.062 | 0.02 | air |  |
| 16 | 2.342 | 0.14 | 1.84666 / 23.8 | element 9 |
| 17 | 1.365 | d17 | air |  |
| 18 | 2.331 | 0.6 | 1.58312 / 59.4 | element 10, asphere |
| 19 | -1.69 | 0.12 | 1.84666 / 23.8 | element 11 |
| 20 | -3.598 | 0.71 | air |  |
| 21 | infinity | 0.88 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -13.16 | 2.207E-02 | -9.331E-03 | -1.57E-03 | 2.801E-03 |
| 14 | -0.4979 | -1.037E-02 | 1.652E-04 | 5.116E-04 | 0 |
| 18 | -1.937 | 1.339E-02 | -1.14E-02 | 1.23E-02 | -2.217E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 4.52 | mm | 0.0181 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 9.75 | mm | 0.039 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 4.4945), `f_3`
  (calculated 9.62302). The printed spaces are rounded, and the values change quickly with them.
