# Zoom lens, 13 elements, 1 to 19.74 mm, f/1.65 to 3.69

- lens: US7187504B2/example-2
- source: US7187504B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.74
- f_number: 1.65 to 3.69
- half_field_deg: 28.75 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pick up apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 19.74 mm
at f/1.65 to 3.69, with a half field of 28.75 to 1.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.75 | 0.15 | 7.15 | 0.47 | 1.91 | 0.426338 |
| 2 | 13.73 | not given | not given | 5.2 | 0.24 | 1.94 | 2.3 | 0.416945 |
| 3 | 19.74 | 3.69 | 1.6 | 6.16 | 0.19 | 0.22 | 3.11 | 0.448549 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.823 | 0.29 | 1.84666 / 23.9 | element 1 |
| 2 | 6.52 | 0.12 | air |  |
| 3 | 7.08 | 0.97 | 1.43387 / 95.1 | element 2 |
| 4 | -35.977 | 0.05 | air |  |
| 5 | 5.567 | 0.85 | 1.496999 / 81.5 | element 3 |
| 6 | 21.044 | d6 | air |  |
| 7 | 14.019 | 0.15 | 1.772499 / 49.6 | element 4 |
| 8 | 2.002 | 0.71 | air |  |
| 9 | -3.012 | 0.15 | 1.603112 / 60.6 | element 5 |
| 10 | 2.809 | 0.21 | air |  |
| 11 | 3.268 | 0.44 | 1.92286 / 18.9 | element 6 |
| 12 | 8.555 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 4.87 | 0.69 | 1.696797 / 55.5 | element 7, asphere |
| 15 | -8.875 | 0.05 | air |  |
| 16 | 11.966 | 0.17 | 1.846659 / 23.8 | element 8 |
| 17 | 2.325 | 1.05 | 1.696797 / 55.5 | element 9 |
| 18 | -3.871 | d18 | air |  |
| 19 | -4.687 | 0.15 | 1.603112 / 60.6 | element 10 |
| 20 | 1.478 | 0.49 | 1.84666 / 23.9 | element 11 |
| 21 | 2.649 | d21 | air |  |
| 22 | 2.381 | 0.15 | 1.84666 / 23.9 | element 12 |
| 23 | 1.148 | 1.05 | 1.583126 / 59.4 | element 13 |
| 24 | -2.582 | 0.24 | air | asphere |
| 25 | infinity | 0.9 | 1.51633 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 3.03353 | -1.17616E-02 | -7.78876E-04 | 3.47377E-05 | 1.53028E-04 | -6.81582E-05 |
| 24 | -2.1389 | -2.59604E-02 | 7.58571E-02 | -2.45756E-02 | -9.179E-02 | 6.35268E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 13.73 | mm | 0.0549 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 19.74 | mm | 0.079 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 19.5571). The
  patent means something else, or the number was misread.
