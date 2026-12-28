# Wide-angle lens, 4 elements, 0.224 mm, f/2.83

- lens: US12392998B2/example-4
- source: US12392998B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.224
- f_number: 2.83
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.224 mm at f/2.83, with
a half field of 59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.045 | 1.5229 / 50.3 | element 1 |
| 3 | 1.111 | 0.035 | 1.63 / 24 | element 2, asphere |
| 4 | 0.1177 | 0.13 | air | asphere |
| 5 | 0.1338 | 0.119 | 1.5229 / 50.3 | element 3, asphere |
| 6 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.053 | air | stop |
| 8 | 0.2364 | 0.068 | 1.5229 / 50.3 | element 4, asphere |
| 9 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 43.4938 | -3.46661E+01 | 9.70226E+04 | -1.33543E+07 | 8.47604E+08 | -2.5218E+10 | 2.77359E+11 |
| 4 | -19.1555 | 6.74896E+02 | -8.57074E+04 | 7.38633E+06 | -3.82658E+08 | 1.0865E+10 | -1.33472E+11 |
| 5 | -7.656 | 3.32416E+02 | -4.71671E+04 | 6.29776E+06 | -5.92395E+08 | 3.21338E+10 | -7.47792E+11 |
| 8 | -75.4882 | 2.56483E+02 | -5.59008E+04 | 7.1829E+06 | -5.22184E+08 | 1.97653E+10 | -3.01523E+11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.224 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.0 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
