# Zoom lens, 5 elements, 1 to 3.18 mm, f/2.69 to 5.65

- lens: US6934092B1/example-1
- source: US6934092B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.18
- f_number: 2.69 to 5.65
- half_field_deg: 33.15 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 5 elements and 3 aspheric surfaces. The focal length is 1 to 3.18 mm at f/2.69 to
5.65, with a half field of 33.15 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.69 | 33.15 | 2.7 | 2.04 | 0.53 | 0.759563 |
| 2 | 2.7 | not given | not given | 0.43 | 0.59 | 1.89 | 0.761745 |
| 3 | 3.18 | 5.65 | 11.6 | 0.39 | 0.29 | 2.28 | 0.769739 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.038 | 0.27 | 1.772499 / 49.6 | element 1 |
| 2 | 1.352 | 0.31 | air |  |
| 3 | 3.049 | 0.21 | 1.693501 / 53.2 | element 2 |
| 4 | 1.329 | 0.63 | air | asphere |
| 5 | 2.036 | 0.4 | 1.698947 / 30.1 | element 3 |
| 6 | 4.03 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 1.147 | 0.69 | 1.583126 / 59.4 | element 4, asphere |
| 9 | -2.254 | 0.04 | air |  |
| 10 | -26.583 | 0.72 | 1.805181 / 25.4 | element 5 |
| 11 | 1.685 | d11 | air | asphere |
| 12 | infinity | 0.83 | 1.51633 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.752762 | -1.4016E-02 | 1.2878E-02 | -3.58445E-03 | -1.65803E-03 |
| 8 | -0.408535 | -3.39944E-02 | -5.36474E-02 | 1.26615E-02 | -1.78521E-02 |
| 11 | 4.02997 | 1.29346E-01 | -6.10686E-02 | 8.45058E-02 | -8.09831E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 3.18 | mm | 0.0127 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 3.1993). The
  patent means something else, or the number was misread.
