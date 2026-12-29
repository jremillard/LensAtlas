# Zoom lens, 9 elements, 1 to 2.98 mm, f/2.78 to 4.6

- lens: US6545819B1/example-5
- source: US6545819B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.98
- f_number: 2.78 to 4.6
- half_field_deg: 35 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 9 elements and 3 aspheric surfaces. The focal length is 1 to 2.98 mm at f/2.78 to 4.6,
with a half field of 35 to 11.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d19 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.78 | 35 | 2.92 | 2.17 | 0.080456 |
| 2 | 1.99 | not given | not given | 0.92 | 3.41 | 0.075789 |
| 3 | 2.98 | 4.6 | 11.9 | 0.25 | 4.64 | 0.077786 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.471 | 0.21 | 1.6747 / 54.9 | element 1 |
| 2 | 1.392 | 0.29 | air | asphere |
| 3 | -8.099 | 0.13 | 1.72342 / 38 | element 2 |
| 4 | 1.731 | 0.19 | air |  |
| 5 | 2.191 | 0.32 | 1.84666 / 23.8 | element 3 |
| 6 | 137.077 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 1.335 | 0.38 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -5.33 | 0.05 | air |  |
| 10 | -2.015 | 0.14 | 1.517417 / 52.4 | element 5 |
| 11 | 1.319 | 0.08 | air |  |
| 12 | 7.466 | 0.08 | 1.84666 / 23.8 | element 6 |
| 13 | 1.351 | 0.35 | 1.772499 / 49.6 | element 7 |
| 14 | -1.958 | d14 | air |  |
| 15 | 2.272 | 0.27 | 1.58313 / 59.5 | element 8, asphere |
| 16 | -7.923 | 0.08 | 1.698947 / 30.1 | element 9 |
| 17 | -31.691 | 0.08 | air |  |
| 18 | infinity | 0.43 | 1.54427 / 70.6 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -3.90048E-02 | 8.55478E-02 | -3.52446E-01 | 5.28091E-01 | -2.97792E-01 |
| 8 | 0 | -2.41197E-02 | 1.74507E-02 | 0 | 0 | 0 |
| 15 | 0 | -5.30968E-02 | -9.80294E-02 | 1.70223E-01 | -2.85852E-01 | 1.85253E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 1.99 | mm | 0.00796 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 2.98 | mm | 0.0119 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
