# Wide-angle lens, 16 elements, 24.26 mm, f/3.56

- lens: US8149524B2/example-1
- source: US8149524B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.26
- f_number: 3.56
- half_field_deg: 54.19
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the same". It has 16 elements and one aspheric surface. The focal length is 24.26
mm at f/3.56, with a half field of 54.19 degrees.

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
- Half field: 54.19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.146 | 3.8 | 1.58313 / 59.4 | element 1 |
| 2 | 13.969 | 7.22 | air | asphere |
| 3 | 27.17 | 1.8 | 1.883 / 40.8 | element 2 |
| 4 | 16.83 | 8.98 | air |  |
| 5 | -56.224 | 1.61 | 1.497 / 81.5 | element 3 |
| 6 | 33.389 | 1.62 | air |  |
| 7 | 42.438 | 7.8 | 1.61601 / 58.7 | element 4 |
| 8 | -23.155 | 1.4 | 1.88397 / 40.8 | element 5 |
| 9 | -68.614 | 5.35 | air |  |
| 10 | 163.816 | 8.61 | 1.796 / 38.1 | element 6 |
| 11 | -16.58 | 1.48 | 1.77236 / 36.1 | element 7 |
| 12 | -49.402 | 10.99 | air |  |
| 13 | infinity | 0.47 | air | stop |
| 14 | 22.758 | 1.2 | 1.78571 / 48.6 | element 8 |
| 15 | 15.678 | 5.07 | 1.67769 / 31.4 | element 9 |
| 16 | 93.75 | 0.84 | air |  |
| 17 | 66.66 | 1.1 | 1.883 / 40.8 | element 10 |
| 18 | 14.237 | 7.73 | 1.554 / 52.2 | element 11 |
| 19 | -18.23 | 1 | 1.84175 / 37.2 | element 12 |
| 20 | 42.468 | 0.49 | air |  |
| 21 | 26.259 | 4.67 | 1.497 / 81.5 | element 13 |
| 22 | -26.675 | 0.15 | air |  |
| 23 | 1824.817 | 1.2 | 1.883 / 40.8 | element 14 |
| 24 | 18.568 | 7.08 | 1.497 / 81.5 | element 15 |
| 25 | -40.152 | 0.15 | air |  |
| 26 | -110.317 | 1.79 | 1.69895 / 30.1 | element 16 |
| 27 | -51.09 | 54.899701 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.660488 | 1.6903E-06 | 5.21355E-11 | 1.39305E-11 | -6.83548E-14 | -1.94007E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.26 | mm | 0.097 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 54.96 | mm | 0.22 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
