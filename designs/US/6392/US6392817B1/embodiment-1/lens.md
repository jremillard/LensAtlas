# Zoom lens, 10 elements, 1 to 2.83 mm, f/2.88 to 2.96

- lens: US6392817B1/embodiment-1
- source: US6392817B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.83
- f_number: 2.88 to 2.96
- half_field_deg: 28.4 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focus type zoom lens and optical
apparatus using the same". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 2.83
mm at f/2.88 to 2.96, with a half field of 28.4 to 10.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.88 | 28.4 | 0.14 | 1.09 | 0.56 | 0.81 | 0.416003 |
| 2 | 1.78 | not given | not given | 0.68 | 0.56 | 0.38 | 0.99 | 0.414154 |
| 3 | 2.83 | 2.96 | 10.8 | 1.03 | 0.2 | 0.38 | 0.99 | 0.423957 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.676 | 0.16 | 1.84666 / 23.9 | element 1 |
| 2 | 2.483 | 0.85 | 1.48749 / 70.2 | element 2 |
| 3 | -19.772 | 0.03 | air |  |
| 4 | 2.066 | 0.52 | 1.772499 / 49.6 | element 3 |
| 5 | 7.758 | d5 | air |  |
| 6 | 48.727 | 0.09 | 1.882997 / 40.8 | element 4 |
| 7 | 0.678 | 0.32 | air |  |
| 8 | -2.975 | 0.08 | 1.517417 / 52.4 | element 5 |
| 9 | 0.763 | 0.37 | 1.84666 / 23.9 | element 6 |
| 10 | 3.243 | d10 | air |  |
| 11 | 1.712 | 0.23 | 1.58313 / 59.4 | element 7 |
| 12 | -2.689 | 0.14 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -2.949 | 0.08 | 1.84666 / 23.9 | element 8 |
| 15 | 1.574 | 0.32 | 1.712995 / 53.9 | element 9 |
| 16 | -3.564 | 0.02 | air |  |
| 17 | 2.936 | 0.29 | 1.6935 / 53.2 | element 10 |
| 18 | -2.06 | d18 | air | asphere |
| 19 | infinity | 0.19 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.2 | 1.55232 / 63.4 |  |
| 21 | infinity | 0.12 | 1.55671 / 58.6 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -17.8442 | -1.81708E-02 | 8.8996E-02 | -2.48568E+00 | 2.40532E+01 | -4.51092E+01 |
| 18 | -3.20254 | 1.49323E-02 | 3.99194E-02 | -1.27077E-01 | -7.50519E-02 | 9.38343E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.78 | mm | 0.00712 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 2.83 | mm | 0.0113 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
