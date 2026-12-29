# Zoom lens, 10 elements, 1 to 10 mm, f/1.85 to 2.65

- lens: US5933283A/example-3
- source: US5933283A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 2.65
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 10 mm at f/1.85 to 2.65, with a half field of 30.85 to 3.4
degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.18 | 2.55 | 1.37 | 0.822956 |
| 2 | 3.39 | not given | not given | 1.68 | 1.05 | 0.5 | 1.693929 |
| 3 | 10 | 2.65 | 3.4 | 2.61 | 0.12 | 1.37 | 0.798553 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.578 | 0.17 | 1.92307 / 18.9 | element 1 |
| 2 | 3.776 | 1.07 | 1.701536 / 41.2 | element 2 |
| 3 | -22.567 | 0.04 | air |  |
| 4 | 3.385 | 0.6 | 1.799516 / 42.2 | element 3 |
| 5 | 11.032 | d5 | air |  |
| 6 | 11.147 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.982 | 0.47 | air |  |
| 8 | -1.352 | 0.12 | 1.651597 / 58.5 | element 5 |
| 9 | 1.408 | 0.46 | 1.846659 / 23.8 | element 6 |
| 10 | -14.917 | d10 | air |  |
| 11 | 1.363 | 0.61 | 1.6691 / 55.4 | element 7, asphere |
| 12 | -14.111 | 0.17 | air |  |
| 13 | infinity | 0.2 | air | stop |
| 14 | 1.623 | 0.12 | 1.922862 / 20.9 | element 8 |
| 15 | 1.024 | d15 | air |  |
| 16 | 1.723 | 0.61 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.646 | 0.12 | 1.846659 / 23.8 | element 10 |
| 18 | -3.976 | 0.18 | air |  |
| 19 | infinity | 0.85 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.07573 | 3.25487E-03 | -5.22703E-03 | 8.94018E-03 | -4.70196E-03 |
| 16 | -1.25939 | 2.01409E-02 | -6.52327E-02 | 1.91489E-01 | -1.6652E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 3.39 | mm | 0.0136 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 10.0735). The
  patent means something else, or the number was misread.
