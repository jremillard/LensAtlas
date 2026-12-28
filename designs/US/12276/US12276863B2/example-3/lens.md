# Wide-angle lens, 3 elements, 0.284 mm, f/2.88

- lens: US12276863B2/example-3
- source: US12276863B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.284
- f_number: 2.88
- half_field_deg: 54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 3 elements and 3 aspheric surfaces. The focal length is 0.284 mm at f/2.88, with
a half field of 54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 2 | infinity | 0.01 | 1.51 / 57.5 | element 1 |
| 3 | 0.13 | 0.18 | air | asphere |
| 4 | 0.205 | 0.13 | 1.55 / 44 | element 2, asphere |
| 5 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 6 | infinity | 0.04 | air | stop |
| 7 | 0.286 | 0.06 | 1.53 / 56 | element 3, asphere |
| 8 | infinity | 0.2 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1.16949 | 2.17835E+01 | 5.8594E+02 | 1.97923E+04 | -1.54923E+06 | 3.88932E+07 |
| 4 | 0.234627 | -8.16279E+00 | -5.63709E+02 | 1.06071E+04 | 3.25696E+05 | -2.41692E+07 |
| 7 | -37.6746 | 1.01499E+02 | -8.41613E+03 | 7.54769E+03 | 4.76035E+07 | -2.17281E+09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.284 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.255 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.372 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.539 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 54.0 deg | 0.28 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- Focused at the printed object distance of 10 mm; with the printed BF of 0.02 the on-axis image is
  slightly less sharp than for an object at 5 mm.
