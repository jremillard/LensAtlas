# Wide-angle lens, 10 elements, 4.2 mm, f/1.62

- lens: US9726867B2/example-8
- source: US9726867B2
- example: Example 8, TABLE-US-00029 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.62
- half_field_deg: 66.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 10 elements and 2 aspheric surfaces. The focal length is 4.2 mm at
f/1.62, with a half field of 66.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.1018 | 1.2042 | 1.58313 / 59.38 | element 1 |
| 2 | 11.8243 | 5.8854 | air |  |
| 3 | 95.2043 | 1.1119 | 1.62041 / 60.29 | element 2 |
| 4 | 13.3171 | 8.2226 | air |  |
| 5 | -61.3749 | 3.2742 | 1.59522 / 67.74 | element 3 |
| 6 | 14.156 | 4.0787 | 1.7495 / 35.28 | element 4 |
| 7 | -33.8617 | 0.2679 | air |  |
| 8 | -24.9566 | 0.8264 | 1.717 / 47.92 | element 5 |
| 9 | -2495.7151 | 14.4447 | air |  |
| 10 | infinity | 8.2572 | air | stop |
| 11 | 13.1377 | 3.3664 | 1.497 / 81.61 | element 6, asphere |
| 12 | -56.8483 | 0.9131 | air | asphere |
| 13 | -392.7156 | 0.7789 | 1.48749 / 70.23 | element 7 |
| 14 | 9 | 5.797 | 1.497 / 81.54 | element 8 |
| 15 | -14.2339 | 0.3713 | air |  |
| 16 | 37.8029 | 0.9975 | 1.72047 / 34.71 | element 9 |
| 17 | 7.4369 | 4.6759 | 1.497 / 81.54 | element 10 |
| 18 | -68.3241 | 7.1084 | air |  |
| 19 | infinity | 1 | 1.51633 / 64.14 |  |
| 20 | infinity | 4.5555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.4893357 | 6.3727187E-06 | -4.8150292E-05 | 9.992508E-06 | -4.454298E-07 | -5.418094E-08 | -6.0591443E-09 | 9.7922643E-10 |
| 12 | -21.202093 | 2.4173847E-04 | -5.2494072E-05 | 1.0419921E-05 | 2.8188904E-08 | -1.3134799E-07 | -5.1844241E-09 | 1.4196949E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
