# Video lens, 10 elements, 1 to 5.7 mm, f/2 to 2.6

- lens: US5138492A/numerical-example-8
- source: US5138492A
- example: Numerical Example 8 in text.md
- type: video lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2 to 2.6
- half_field_deg: 25.8 to 4.85
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 5.7
mm at f/2 to 2.6, with a half field of 25.8 to 4.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 25.8 | 0.23 | 1.73 | 0.8 | 0.6803089 |
| 2 | 3.07 | not given | not given | 1.31 | 0.65 | 0.3 | 1.170598 |
| 3 | 5.7 | 2.6 | 4.85 | 1.77 | 0.18 | 0.8 | 0.6900512 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.7467 | 0.136 | 1.80518 / 25.4 | element 1 |
| 2 | 2.97 | 0.5136 | 1.60311 / 60.7 | element 2 |
| 3 | -7.339 | 0.0302 | air |  |
| 4 | 2.1859 | 0.3172 | 1.7725 / 49.6 | element 3 |
| 5 | 5.6298 | d5 | air |  |
| 6 | -128.7751 | 0.0755 | 1.7859 / 44.2 | element 4 |
| 7 | 0.7747 | 0.3215 | air |  |
| 8 | -1.1398 | 0.0755 | 1.51742 / 52.4 | element 5 |
| 9 | 1.1398 | 0.2417 | 1.84666 / 23.8 | element 6 |
| 10 | 23.6055 | d10 | air |  |
| 11 | infinity | 0.18 | air | stop |
| 12 | 1.5626 | 0.423 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -8.0568 | d13 | air |  |
| 14 | 2.2319 | 0.0755 | 1.84666 / 23.8 | element 8 |
| 15 | 0.9784 | 0.0346 | air |  |
| 16 | 1.1519 | 0.5136 | 1.58313 / 59.4 | element 9 |
| 17 | -2.1947 | 0.7553 | air | asphere |
| 18 | infinity | 0.8459 | 1.51633 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -6.4745E-02 | 3.5672E-03 | -3.1136E-02 |
| 17 | 0 | -2.8575E-02 | 4.9353E-02 | -3.4225E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 8 in text.md |
| f_2 | focal length | position 2 | 3.07 | mm | 0.0123 | printed | Numerical Example 8 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0228 | printed | Numerical Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the lens scaled to the shortest focal length 1; the numbers are entered as mm.
- In the text the indices from N7 on stand one line too high, at the space in front of their lens (a
  plane stop with an index, for example). They are moved to the lens behind it, as in numerical
  example 4, where the lines are right.
- B, C and D are the aspheric terms of 4th, 6th and 8th order; R_0 is the radius at the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
