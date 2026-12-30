# Zoom lens, 10 elements, 1 to 5.56 mm, f/1.8 to 2.4

- lens: US5134524A/example-10
- source: US5134524A
- example: Example 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.56
- f_number: 1.8 to 2.4
- half_field_deg: 24.55 to 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens". It has 10
elements and one aspheric surface. The focal length is 1 to 5.56 mm at f/1.8 to 2.4, with a half
field of 24.55 to 4.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 24.55 | 0.1 | 1.91 | 1.38 | 0.72726 |
| 2 | 2.49 | not given | not given | 1.84 | 0.85 | 1.1 | 1.009945 |
| 3 | 5.56 | 2.4 | 4.7 | 2.86 | 0.23 | 1.42 | 0.682189 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.927 | 0.139 | 1.80518 / 25.4 | element 1 |
| 2 | 3.812 | 0.494 | 1.60311 / 60.7 | element 2 |
| 3 | -19.739 | 0.021 | air |  |
| 4 | 3.122 | 0.322 | 1.61271 / 58.8 | element 3 |
| 5 | 8.993 | d5 | air |  |
| 6 | 2.437 | 0.086 | 1.7495 / 35.3 | element 4 |
| 7 | 0.802 | 0.36 | air |  |
| 8 | -1.098 | 0.086 | 1.53172 / 48.9 | element 5 |
| 9 | 1.25 | 0.247 | 1.84666 / 23.9 | element 6 |
| 10 | 113.103 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 1.721 | 0.301 | 1.51633 / 64.1 | element 7, asphere |
| 13 | -5.555 | d13 | air |  |
| 14 | 80.968 | 0.086 | 1.84666 / 23.9 | element 8 |
| 15 | 1.913 | 0.064 | air |  |
| 16 | 2.649 | 0.268 | 1.60311 / 60.7 | element 9 |
| 17 | -2.328 | 0.016 | air |  |
| 18 | 1.712 | 0.258 | 1.51633 / 64.1 | element 10 |
| 19 | infinity | 0.537 | air |  |
| 20 | infinity | 0.645 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.769E-02 | -2.347E-02 | 2.179E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 2.49 | mm | 0.00996 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 5.56 | mm | 0.0222 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 5.5855). The
  patent means something else, or the number was misread.
