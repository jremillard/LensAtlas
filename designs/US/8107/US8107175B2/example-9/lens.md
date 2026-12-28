# Camera lens, 5 elements, 18.71 mm, f/2.82

- lens: US8107175B2/example-9
- source: US8107175B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.71
- f_number: 2.82
- half_field_deg: 38.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle lens, optical apparatus, and method
for manufacturing wide-angle lens". It has 5 elements and 2 aspheric surfaces. The focal length is
18.71 mm at f/2.82, with a half field of 38.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.2621 | 1.62 | 1.58313 / 59.46 | element 1 |
| 2 | 8.9855 | 13.98 | air | asphere |
| 3 | 16.8513 | 3.15 | 1.804 / 46.58 | element 2 |
| 4 | -191.2235 | 4.0499 | air |  |
| 5 | infinity | 2.8 | air | stop |
| 6 | -42.0481 | 1.1 | 1.6727 / 32.11 | element 3 |
| 7 | 9.937 | 4.2 | 1.59201 / 67.02 | element 4 |
| 8 | -20.6093 | 7.16137 | air | asphere |
| 9 | 90 | 1.88 | 1.741 / 52.67 | element 5 |
| 10 | -344.6378 | 17.362451 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.3465 | 1.8835E-04 | 2.7229E-07 | 1.8553E-09 | 3.2823E-11 |
| 8 | 0 | 8.4311E-05 | 1.2541E-06 | -4.5796E-08 | 9.0906E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.71011 | mm | 0.0748 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.36258 | mm | 0.0695 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.85 deg | 14.75 | mm | 0.295 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
