# Zoom lens, 4 elements, 1 to 2.57 mm, f/2.85 to 4.18

- lens: US6934092B1/example-4
- source: US6934092B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.57
- f_number: 2.85 to 4.18
- half_field_deg: 32.2 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 4 elements and 3 aspheric surfaces. The focal length is 1 to 2.57 mm at f/2.85 to
4.18, with a half field of 32.2 to 13.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d7 | d9 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 32.2 | 4.2 | 1.16 | 0.51 | 0.616964 |
| 2 | 2.22 | not given | not given | 0.8 | 0.39 | 1.2 | 0.61044 |
| 3 | 2.57 | 4.18 | 13.8 | 0.44 | 0.28 | 1.39 | 0.618095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.676 | 0.26 | 1.696797 / 55.5 | element 1 |
| 2 | 1.51 | 0.42 | air |  |
| 3 | 2.624 | 0.21 | 1.693501 / 53.2 | element 2 |
| 4 | 1.148 | 0.39 | air | asphere |
| 5 | 1.666 | 0.39 | 1.698947 / 30.1 | element 3 |
| 6 | 3.315 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 0.9 | 1.28 | 1.496999 / 81.5 | element 4, asphere |
| 9 | 3.814 | d9 | air | asphere |
| 10 | infinity | 0.8 | 1.51633 / 64.2 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.81994 | 1.06357E-01 | -3.27203E-03 | -9.67866E-03 | 2.57786E-03 |
| 8 | -0.0707393 | -4.42876E-02 | -9.75518E-02 | 5.88472E-01 | -1.46412E+00 |
| 9 | 43.0997 | 2.9052E-01 | 2.79491E-01 | 2.3265E+00 | -5.61094E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 2.22 | mm | 0.00888 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 2.57 | mm | 0.0103 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
