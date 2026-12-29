# Camera lens, 6 elements, 1 mm, f/1.97

- lens: US8508855B2/table-1
- source: US8508855B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.97
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Projection lens and projection-type display
apparatus using the lens". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at
f/1.97, with a half field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 71.921 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.447 | 0.234 | 1.5101 / 56.2 | element 1, asphere |
| 2 | 9.095 | 0.054 | air | asphere |
| 3 | 0.942 | 0.221 | 1.8 / 48 | element 2 |
| 4 | -0.962 | 0.014 | air |  |
| 5 | 0.53 | 0.147 | 1.8 / 48 | element 3 |
| 6 | 0.708 | 0.106 | air |  |
| 7 | -0.938 | 0.054 | 1.8467 / 23.8 | element 4 |
| 8 | 0.734 | 0.062 | air |  |
| 9 | 12.068 | 0.17 | 1.724 / 55.3 | element 5 |
| 10 | -0.663 | 0.108 | air |  |
| 11 | infinity | 0.806 | 1.5163 / 64.1 |  |
| 12 | infinity | 0.072 | air |  |
| 13 | 1.327 | 0.18 | 1.8061 / 40.9 | element 6 |
| 14 | infinity | 0.06 | air |  |
| 15 | infinity | 0.108 | 1.5163 / 64.1 |  |
| 16 | infinity | -0.002574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.04753E+00 | -4.78664E+00 | -6.07153E+00 | 4.48877E-01 | 2.01341E+01 | 2.03388E+01 | 1.34286E+02 |
| 2 | 0 | 3.71334E+00 | 1.83536E-01 | -1.2913E+01 | -1.05036E+01 | 5.31486E+01 | 1.2034E+02 | -2.7379E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
