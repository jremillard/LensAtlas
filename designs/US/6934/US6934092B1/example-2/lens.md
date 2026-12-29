# Zoom lens, 5 elements, 1 to 3.15 mm, f/2.85 to 5.65

- lens: US6934092B1/example-2
- source: US6934092B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.15
- f_number: 2.85 to 5.65
- half_field_deg: 33.15 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
the same". It has 5 elements and 3 aspheric surfaces. The focal length is 1 to 3.15 mm at f/2.85 to
5.65, with a half field of 33.15 to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.85 | 33.15 | 3.89 | 0.53 | 0.735849 |
| 2 | 2.68 | not given | not given | 0.73 | 1.95 | 0.728572 |
| 3 | 3.15 | 5.65 | 11.7 | 0.45 | 2.35 | 0.721194 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.917 | 0.27 | 1.772499 / 49.6 | element 1 |
| 2 | 1.371 | 0.36 | air |  |
| 3 | 2.803 | 0.21 | 1.693501 / 53.2 | element 2 |
| 4 | 1.268 | 0.64 | air | asphere |
| 5 | 1.712 | 0.4 | 1.698947 / 30.1 | element 3 |
| 6 | 2.503 | d6 | air |  |
| 7 | infinity | 0.29 | air | stop |
| 8 | 1.127 | 0.69 | 1.583126 / 59.4 | element 4, asphere |
| 9 | -2.352 | 0.04 | air |  |
| 10 | 306.001 | 0.72 | 1.84666 / 23.8 | element 5 |
| 11 | 1.745 | d11 | air | asphere |
| 12 | infinity | 0.83 | 1.51633 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.20367 | 3.30556E-02 | 7.80093E-03 | -6.28237E-03 | 7.51183E-04 |
| 8 | -0.502004 | -2.86958E-02 | -5.57241E-02 | 4.16164E-02 | -4.39216E-02 |
| 11 | 3.95146 | 1.26054E-01 | -3.70316E-02 | 1.11331E+00 | -8.41197E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.68 | mm | 0.0107 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 3.15 | mm | 0.0126 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
