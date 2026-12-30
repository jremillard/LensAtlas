# Camera lens, 4 elements

- lens: US9239514B2/embodiment-1
- source: US9239514B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 20.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Sony Corporation from the patent "Imaging apparatus and electronic device for
producing stereoscopic images". It has 4 elements and 7 aspheric surfaces. The patent prints no focal length; the table gives 10.37 mm, with a half field of 20.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 20.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.01 | 1.938 | 1.53 / 55.8 | element 1 |
| 2 | 2.844 | 1.626 | air | asphere |
| 3 | infinity | 0.3 | 1.52 / 64.2 |  |
| 4 | infinity | 1.027 | air |  |
| 5 | 6.894 | 1.116 | 1.53 / 55.8 | element 2, asphere |
| 6 | -7.518 | 2.007 | air | asphere |
| 7 | -1.683 | 1.615 | 1.61 / 27 | element 3, asphere |
| 8 | -4.503 | 0.08 | air | asphere |
| 9 | 6.19 | 2.798 | 1.53 / 55.8 | element 4, asphere |
| 10 | -7.058 | 6 | air | asphere |
| 11 | infinity | 0.5 | 1.52 / 64.2 |  |
| 12 | infinity | 0.992 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.196 | -7.49E-04 | 8.76E-05 | -7.68E-05 | 1.223E-05 |
| 5 | -1 | -2.7E-03 | -9.49E-05 | 3.6E-05 | -1.97E-07 |
| 6 | 0.018 | -5.46E-03 | 2.3E-04 | 9.25E-06 | 2.33E-06 |
| 7 | -1 | 2.77E-02 | -1.71E-03 | 5.44E-05 | 5.66E-09 |
| 8 | -0.776 | 1.34E-02 | -6.89E-05 | -5.07E-05 | 2.37E-06 |
| 9 | -0.514 | -3.27E-03 | 2.31E-04 | -1.16E-05 | 2.65E-07 |
| 10 | -0.048 | -9E-04 | 1.09E-04 | -4.19E-06 | 1.11E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.992 | mm | 0.21 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 10.37 mm follows from the table.
