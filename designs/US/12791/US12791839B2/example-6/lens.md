# Camera lens, 5 elements, 28.07 mm, f/3.5

- lens: US12791839B2/example-6
- source: US12791839B2
- example: Numerical Example 6, TABLE-US-00019 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.07
- f_number: 3.5
- half_field_deg: 37.59
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and apparatus including
optical system". It has 5 elements and 2 aspheric surfaces. The focal length is 28.07 mm at f/3.5,
with a half field of 37.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.588 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.396 | 0.81 | 2.00069 / 25.5 | element 1 |
| 2 | 18.559 | 2.77 | air |  |
| 3 | infinity | 1.3 | air | stop |
| 4 | -10.693 | 0.5 | 1.75211 / 25 | element 2 |
| 5 | 29.792 | 3.2 | 1.816 / 46.6 | element 3 |
| 6 | -13.198 | 1.37 | air |  |
| 7 | 41.129 | 1.73 | 2.001 / 29.1 | element 4 |
| 8 | -165.45 | 8.12 | air |  |
| 9 | -12.336 | 1.7 | 1.535 / 55.7 | element 5, asphere |
| 10 | -21.128 | 15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | 1.19175E-04 | -2.16613E-07 |
| 10 | 0 | 1.62337E-04 | -3.78328E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.07 | mm | 0.112 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15 | mm | 0.06 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.588 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
