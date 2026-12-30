# Projection lens, 10 elements, 40.71 mm, f/3.3

- lens: US6188522B1/example-8
- source: US6188522B1
- example: Example 8 (Table 8) in text.md
- type: projection lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40.71
- f_number: 3.3
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens and
projector using the same". It has 10 elements and 2 aspheric surfaces. The focal length is 40.71 mm
at f/3.3, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.82 | 2 | 1.497 / 81.5 | element 1 |
| 2 | 12.676 | 5.6 | 1.50137 / 56.46 | element 2 |
| 3 | -55.012 | 1.3 | air |  |
| 4 | 204.097 | 4 | 1.7495 / 35 | element 3 |
| 5 | -68.884 | 1.5 | 1.76182 / 26.61 | element 4 |
| 6 | 82.4 | 1 | air |  |
| 7 | 64.956 | 4 | 1.688893 / 31.16 | element 5, asphere |
| 8 | -49.121 | 4.5 | air |  |
| 9 | infinity | 10 | air | stop |
| 10 | -11.222 | 2 | 1.78472 / 25.7 | element 6 |
| 11 | -83.959 | 7.1 | 1.62299 / 58.12 | element 7 |
| 12 | -14.648 | 5.5 | air |  |
| 13 | -21.545 | 4.2 | 1.51645 / 56.01 | element 8 |
| 14 | -22.559 | 0.5 | air | asphere |
| 15 | -51.388 | 13.3 | 1.62299 / 58.12 | element 9 |
| 16 | -21.832 | 5.2 | air |  |
| 17 | infinity | 31.5 | 1.5168 / 64.2 | element 10 |
| 18 | infinity | 19.34894 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 4.90005E-06 | 0 | 0 | 0 |
| 14 | 0 | 2.97306E-05 | 5.67811E-08 | 2.12862E-10 | -5.60088E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40.71 | mm | 0.163 | printed | Example 8 (Table 8) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints r1 = -39.82. This is a misprint for -37.82: Examples 9 and 10 use the same
  cemented doublet and print -37.82, and only with that value the printed focal length follows
  (40.74 against 41.10).
- The patent prints 20.1 for the distance to the image, for a screen at a finite distance. The table
  gives 19.35 for an object at infinity. A screen at 2.5 m gives 20.05.
- The table marks no stop. Surface 9 is a plane in air between the lens groups, so it is taken as
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
