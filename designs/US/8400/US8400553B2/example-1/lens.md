# Optical disc lens or collimator, 4 elements, 3.826 mm, f/2.8

- lens: US8400553B2/example-1
- source: US8400553B2
- example: Example 1, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.826
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Panasonic Corporation from the patent "Image pickup lens and
image pickup device using the same". It has 4 elements and 8 aspheric surfaces. The focal length is
3.826 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9625 | 0.986 | 1.4845 / 70.2 | element 1, asphere |
| 2 | -2.4131 | 0.1 | air | asphere |
| 3 | 4.525 | 0.38 | 1.607 / 27.5 | element 2, asphere |
| 4 | 1.6291 | 0.738 | air | asphere |
| 5 | -5.4217 | 0.887 | 1.5311 / 55.8 | element 3, asphere |
| 6 | -1.1993 | 0.1 | air | asphere |
| 7 | 5.8636 | 0.774 | 1.5311 / 55.8 | element 4, asphere |
| 8 | 1.1153 | 0.807 | air | asphere |
| 9 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.037069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.3958 | -1.605063E-02 | -1.775217E-02 | -6.375651E-03 | 4.748431E-04 | 4.36201E-10 |
| 2 | -1.190565 | -5.277988E-03 | -1.839253E-02 | 2.428842E-02 | -1.71903E-02 | -5.112581E-03 |
| 3 | -39.39273 | -2.664002E-02 | 1.480557E-02 | 3.191975E-02 | -1.979631E-02 | -5.765508E-04 |
| 4 | -4.688682 | 1.66703E-02 | 3.200116E-03 | 7.65428E-03 | 4.990931E-03 | -4.838134E-03 |
| 5 | -24.82154 | 2.235895E-02 | -2.260976E-02 | 2.037356E-03 | -1.154134E-03 | 1.266289E-03 |
| 6 | -3.630105 | -5.200594E-02 | 1.363934E-02 | -1.010547E-02 | 3.408508E-03 | -1.315153E-04 |
| 7 | 1.283276 | -9.883002E-02 | 1.871959E-03 | 4.390132E-03 | 5.697594E-04 | -2.881071E-04 |
| 8 | -4.611259 | -6.158202E-02 | 1.693792E-02 | -4.542361E-03 | 7.185683E-04 | -4.683602E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.826 | mm | 0.0153 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
