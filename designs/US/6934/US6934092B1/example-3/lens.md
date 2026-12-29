# Zoom lens, 4 elements, 1 to 2.65 mm, f/2.85 to 4.53

- lens: US6934092B1/example-3
- source: US6934092B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.65
- f_number: 2.85 to 4.53
- half_field_deg: 33.15 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 4 elements and 3 aspheric surfaces. The focal length is 1 to 2.65 mm at f/2.85 to
4.53, with a half field of 33.15 to 13.8 degrees. The table gives 3 positions.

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
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 33.15 | 4.48 | 0.53 | 0.731457 |
| 2 | 2.29 | not given | not given | 0.83 | 1.4 | 0.727749 |
| 3 | 2.65 | 4.53 | 13.8 | 0.44 | 1.65 | 0.723059 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.851 | 0.27 | 1.719995 / 50.2 | element 1 |
| 2 | 1.458 | 0.45 | air |  |
| 3 | 2.563 | 0.21 | 1.693501 / 53.2 | element 2 |
| 4 | 1.317 | 0.51 | air | asphere |
| 5 | 1.755 | 0.4 | 1.698947 / 30.1 | element 3 |
| 6 | 2.575 | d6 | air |  |
| 7 | infinity | 0.29 | air | stop |
| 8 | 1.072 | 1.33 | 1.583126 / 59.4 | element 4, asphere |
| 9 | 4.825 | d9 | air | asphere |
| 10 | infinity | 0.83 | 1.51633 / 64.2 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.66705 | 6.47571E-02 | -1.80043E-03 | -7.71257E-03 | 1.52496E-03 |
| 8 | 0.18795 | -3.78366E-02 | -4.2724E-02 | 5.35924E-02 | -2.12822E-01 |
| 9 | 20.767 | 2.46411E-01 | 1.70155E-01 | 1.20576E+00 | -3.19385E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.29 | mm | 0.00916 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 2.65 | mm | 0.0106 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
