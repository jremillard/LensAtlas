# Zoom lens, 10 elements, 1 to 5.97 mm, f/1.85 to 2.15

- lens: US6094312A/example-19
- source: US6094312A
- example: Example 19, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.97
- f_number: 1.85 to 2.15
- half_field_deg: 30.85 to 5.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 10 elements
and 2 aspheric surfaces. The focal length is 1 to 5.97 mm at f/1.85 to 2.15, with a half field of
30.85 to 5.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.2 | 2.35 | 0.29 | 1.06 | 0.519788 |
| 2 | 3.71 | not given | not given | 1.79 | 0.75 | 0.87 | 0.48 | 0.518139 |
| 3 | 5.97 | 2.15 | 5.7 | 2.24 | 0.3 | 0.78 | 0.57 | 0.511688 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.447 | 0.28 | 1.846659 / 23.8 | element 1 |
| 2 | 4.213 | 2.16 | 1.603112 / 60.7 | element 2 |
| 3 | 283.391 | 0.04 | air |  |
| 4 | 3.153 | 1.01 | 1.638539 / 55.4 | element 3 |
| 5 | 6.691 | d5 | air |  |
| 6 | 5.555 | 0.12 | 1.806098 / 41 | element 4 |
| 7 | 0.968 | 0.46 | air |  |
| 8 | -2.452 | 0.12 | 1.806098 / 41 | element 5 |
| 9 | 2.041 | 0.21 | air |  |
| 10 | 2.255 | 0.44 | 1.846659 / 23.8 | element 6 |
| 11 | 33.376 | d11 | air |  |
| 12 | infinity | 0.27 | air | stop |
| 13 | 2.269 | 0.73 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -1.858 | d14 | air |  |
| 15 | -7.346 | 0.2 | 1.846659 / 23.8 | element 8 |
| 16 | 3.046 | d16 | air |  |
| 17 | 1.894 | 0.15 | 1.846659 / 23.8 | element 9 |
| 18 | 1.273 | 0.02 | air |  |
| 19 | 1.353 | 0.85 | 1.583126 / 59.4 | element 10 |
| 20 | -2.013 | 0.49 | air | asphere |
| 21 | infinity | 1.05 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.654 | -5.606E-02 | -1.108E-02 | 1.205E-02 | -1.465E-02 |
| 20 | -0.5997 | 3.118E-02 | -5.914E-03 | -1.378E-02 | -0.00186 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 19 in text.md |
| f_2 | focal length | position 2 | 3.71 | mm | 0.0148 | printed | lens table of Example 19 in text.md |
| f_3 | focal length | position 3 | 5.97 | mm | 0.0239 | printed | lens table of Example 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 3.72735), `f_3`
  (calculated 6.00182). The patent means something else, or the number was misread.
