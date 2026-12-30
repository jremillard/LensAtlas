# Wide-angle lens, 12 elements, 0.801 mm, f/3.6

- lens: US12085707B2/example-9
- source: US12085707B2
- example: Example 9, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.801
- f_number: 3.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system and image pickup
apparatus using the same". It has 12 elements and 3 aspheric surfaces. The focal length is 0.801 mm
at f/3.6, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.883 / 40.76 | element 1 |
| 2 | 0.8666 | 0.5899 | air | asphere |
| 3 | -67.891 | 0.4204 | 1.62004 / 36.26 | element 2 |
| 4 | -11.648 | 0.225 | air |  |
| 5 | -1.9029 | 0.25 | 1.804 / 46.57 | element 3 |
| 6 | 2.7315 | 0.6194 | 1.80518 / 25.42 | element 4 |
| 7 | -3.0429 | 0.294 | air |  |
| 8 | 1.7618 | 0.4866 | 1.51633 / 64.14 | element 5, asphere |
| 9 | 2.1 | 1.26851 | air |  |
| 10 | 1.8693 | 0.8282 | 1.63854 / 55.38 | element 6 |
| 11 | -1.266 | 0.25 | 1.801 / 34.97 | element 7 |
| 12 | 255.5774 | 0.1 | air |  |
| 13 | infinity | 0.1 | air | stop |
| 14 | 1.5979 | 0.819 | 1.801 / 34.97 | element 8 |
| 15 | 0.7863 | 0.65 | 1.497 / 81.54 | element 9 |
| 16 | 2.2032 | 0.2 | air | asphere |
| 17 | 1.4729 | 0.85 | 1.497 / 81.54 | element 10 |
| 18 | -2.4872 | 0.3 | 1.816 / 46.62 | element 11 |
| 19 | -9.6848 | 0.2 | air |  |
| 20 | infinity | 0.4 | 1.494 / 75.01 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | 3.186 | 0.561 | 1.76182 / 26.52 | element 12 |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.0259 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.4408 | -1.1358E-01 | 1.3043E-02 | -2.8998E-02 |
| 8 | 0.2651 | -1.5431E-02 | 6.8384E-03 | 0 |
| 16 | 0 | 1.2142E-01 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.80064 | mm | 0.006 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
- The space after surface 7, 9 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
