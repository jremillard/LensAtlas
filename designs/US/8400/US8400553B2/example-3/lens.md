# Optical disc lens or collimator, 4 elements, 3.68 mm, f/2.8

- lens: US8400553B2/example-3
- source: US8400553B2
- example: Example 3, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Panasonic Corporation from the patent "Image pickup lens and
image pickup device using the same". It has 4 elements and 8 aspheric surfaces. The focal length is
3.68 mm at f/2.8.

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
| 1 | 3.5785 | 1.075 | 1.5311 / 55.8 | element 1, asphere |
| 2 | -2.0134 | 0.099 | air | asphere |
| 3 | -168.4462 | 0.587 | 1.607 / 27.5 | element 2, asphere |
| 4 | 1.9062 | 0.552 | air | asphere |
| 5 | -6.3557 | 0.911 | 1.5311 / 55.8 | element 3, asphere |
| 6 | -1.2544 | 0.099 | air | asphere |
| 7 | 3.0543 | 0.741 | 1.5311 / 55.8 | element 4, asphere |
| 8 | 1.0519 | 0.842 | air | asphere |
| 9 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.042036 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -4.6933 | -1.982347E-02 | -1.12844E-02 | -1.567235E-02 | -6.178335E-03 | 1.749105E-02 |
| 2 | -1.167558 | 1.59991E-02 | -4.064795E-02 | 3.352266E-02 | -1.21428E-02 | -1.006623E-02 |
| 3 | 0 | -3.913241E-02 | 1.631289E-02 | 2.386324E-02 | -1.236788E-02 | -3.679856E-03 |
| 4 | -4.738156 | 3.956638E-03 | 3.311654E-03 | 4.306901E-03 | 5.511591E-05 | -9.669965E-04 |
| 5 | -72.36516 | 4.017278E-02 | -1.32723E-02 | 2.819702E-03 | -1.327344E-04 | 2.899918E-05 |
| 6 | -3.847234 | -2.870256E-02 | 1.816544E-02 | -4.62433E-03 | 1.937123E-03 | -2.59399E-04 |
| 7 | -3.251764 | -7.240318E-02 | 1.223459E-02 | -3.295439E-05 | -1.038379E-04 | 4.741003E-06 |
| 8 | -4.337747 | -4.091895E-02 | 8.366574E-03 | -1.642497E-03 | 1.736946E-04 | -6.521814E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
