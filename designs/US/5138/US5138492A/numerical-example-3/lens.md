# Video lens, 10 elements, 1 to 5.7 mm, f/2.05 to 2.58

- lens: US5138492A/numerical-example-3
- source: US5138492A
- example: Numerical Example 3 in text.md
- type: video lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2.05 to 2.58
- half_field_deg: 26.2 to 4.95
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 5.7
mm at f/2.05 to 2.58, with a half field of 26.2 to 4.95 degrees. The table gives 3 positions.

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
| 1 | 1 | 2.05 | 26.2 | 0.2 | 2 | 0.8 | 0.6010152 |
| 2 | 2.66 | not given | not given | 1.34 | 0.86 | 0.34 | 1.056349 |
| 3 | 5.7 | 2.58 | 4.95 | 2.01 | 0.19 | 0.8 | 0.6066878 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.1045 | 0.1385 | 1.80518 / 25.4 | element 1 |
| 2 | 3.1293 | 0.5692 | 1.60311 / 60.7 | element 2 |
| 3 | -9.1395 | 0.0308 | air |  |
| 4 | 2.4703 | 0.3385 | 1.7725 / 49.6 | element 3 |
| 5 | 6.9013 | d5 | air |  |
| 6 | 15.9429 | 0.0923 | 1.7859 / 44.2 | element 4 |
| 7 | 0.817 | 0.3674 | air |  |
| 8 | -1.2363 | 0.0769 | 1.51742 / 52.4 | element 5 |
| 9 | 1.2363 | 0.2923 | 1.84666 / 23.8 | element 6 |
| 10 | -137.6828 | d10 | air |  |
| 11 | infinity | 0.1846 | air | stop |
| 12 | 1.5341 | 0.4154 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -13.3777 | d13 | air |  |
| 14 | 2.0691 | 0.0769 | 1.84666 / 23.8 | element 8 |
| 15 | 0.939 | 0.0366 | air |  |
| 16 | 1.1207 | 0.5231 | 1.58313 / 59.4 | element 9 |
| 17 | -2.4869 | 0.7692 | air | asphere |
| 18 | infinity | 0.8615 | 1.51633 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.7575E-02 | 9.5912E-03 | -3.7113E-02 |
| 17 | 0 | -4.9166E-02 | 8.3806E-02 | -4.6376E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 2.66 | mm | 0.0106 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0228 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the lens scaled to the shortest focal length 1; the numbers are entered as mm.
- In the text the indices from N7 on stand one line too high, at the space in front of their lens (a
  plane stop with an index, for example). They are moved to the lens behind it, as in numerical
  example 4, where the lines are right.
- B, C and D are the aspheric terms of 4th, 6th and 8th order; R_0 is the radius at the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
