# Zoom lens, 10 elements, 1 to 10 mm, f/1.84 to 2.64

- lens: US5933283A/example-4
- source: US5933283A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.84 to 2.64
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 1 to 10 mm at f/1.84 to 2.64, with a half field of 30.8 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.84 | 30.8 | 0.17 | 2.45 | 1.48 | 0.794886 |
| 2 | 5.04 | not given | not given | 2.01 | 0.62 | 0.55 | 1.743666 |
| 3 | 10 | 2.64 | not given | 2.53 | 0.1 | 1.48 | 0.837558 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.98 | 0.17 | 1.92286 / 20.9 | element 1 |
| 2 | 4.18 | 1.1 | 1.78589 / 44.2 | element 2 |
| 3 | -19.421 | 0 | air |  |
| 4 | 3 | 0.55 | 1.77249 / 49.6 | element 3 |
| 5 | 6.278 | d5 | air |  |
| 6 | 5.431 | 0.12 | 1.88299 / 40.8 | element 4 |
| 7 | 0.949 | 0.49 | air |  |
| 8 | -1.178 | 0.12 | 1.66671 / 48.3 | element 5 |
| 9 | 1.518 | 0.42 | 1.84665 / 23.8 | element 6 |
| 10 | -10.463 | d10 | air |  |
| 11 | 1.419 | 0.61 | 1.58312 / 59.4 | element 7, asphere |
| 12 | -4.395 | 0.17 | air | asphere |
| 13 | infinity | 0.19 | air | stop |
| 14 | 1.638 | 0.12 | 1.92286 / 20.9 | element 8 |
| 15 | 1.107 | d15 | air |  |
| 16 | 1.981 | 0.54 | 1.58312 / 59.4 | element 9, asphere |
| 17 | -1.745 | 0.12 | 1.84665 / 23.8 | element 10 |
| 18 | -3.575 | 0.18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.543 | 1.372E-02 | -1.849E-03 | 9.079E-03 | -2.99E-03 |
| 12 | -9.27 | -1.172E-03 | 7.837E-03 | 0 | 0 |
| 16 | -0.04313 | -1.153E-02 | 8.98E-03 | -3.936E-03 | -9.666E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 5.04 | mm | 0.0202 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 5.01691), `f_3`
  (calculated 9.93117). The patent means something else, or the number was misread.
