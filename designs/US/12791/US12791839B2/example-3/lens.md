# Camera lens, 6 elements, 26.3 mm, f/3.2

- lens: US12791839B2/example-3
- source: US12791839B2
- example: Numerical Example 3, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.3
- f_number: 3.2
- half_field_deg: 39.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and apparatus including
optical system". It has 6 elements and 2 aspheric surfaces. The focal length is 26.3 mm at f/3.2,
with a half field of 39.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.392 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.659 | 1.08 | 1.95375 / 32.3 | element 1 |
| 2 | 30.241 | 0.45 | 1.84666 / 23.8 | element 2 |
| 3 | 18.784 | 2.18 | air |  |
| 4 | infinity | 1.73 | air | stop |
| 5 | -11.073 | 0.5 | 1.75211 / 25 | element 3 |
| 6 | 40.242 | 2.81 | 1.883 / 40.8 | element 4 |
| 7 | -20.286 | 0.2 | air |  |
| 8 | 71.833 | 3.32 | 1.883 / 40.8 | element 5 |
| 9 | -21.327 | 6.04 | air |  |
| 10 | -10.968 | 1.7 | 1.535 / 55.7 | element 6, asphere |
| 11 | -21.394 | 14.99 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 1.10643E-04 | -2.30262E-08 | -2.9055E-09 |
| 11 | 0 | 1.79791E-04 | -5.25593E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.3 | mm | 0.105 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 14.99 | mm | 0.06 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.392 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
