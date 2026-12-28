# Camera lens, 12 elements, 4.65 mm, f/1.85

- lens: US7835084B2/example-2
- source: US7835084B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 1.85
- half_field_deg: 35.75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera equipped with
the same". It has 12 elements and 3 aspheric surfaces. The focal length is 4.65 mm at f/1.85, with a
half field of 35.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.567 | 2 | 1.92286 / 18.9 | element 1 |
| 2 | 30.279 | 6.36 | 1.772499 / 49.6 | element 2 |
| 3 | 892.141 | 0.2 | air |  |
| 4 | 25.134 | 3.3 | 1.882997 / 40.8 | element 3 |
| 5 | 51.742 | 0.7 | air |  |
| 6 | 54.85 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 6.657 | 2.93 | air |  |
| 8 | 197.107 | 0.65 | 1.834 / 37.2 | element 5 |
| 9 | 15.315 | 1.25 | air |  |
| 10 | -38.282 | 0.65 | 1.834 / 37.2 | element 6 |
| 11 | 30.242 | 0.67 | air |  |
| 12 | 17.313 | 1.91 | 1.92286 / 18.9 | element 7 |
| 13 | -71.811 | 22.64 | air |  |
| 14 | infinity | 1.75 | air | stop |
| 15 | 8.469 | 3.23 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -58.64 | 0.27 | air |  |
| 17 | 12.433 | 1.87 | 1.583126 / 59.4 | element 9, asphere |
| 18 | 105.804 | 0.6 | 1.8061 / 33.3 | element 10 |
| 19 | 7.147 | 6.68 | air |  |
| 20 | 13.115 | 3.83 | 1.583126 / 59.4 | element 11, asphere |
| 21 | -7.443 | 0.6 | 1.84666 / 23.9 | element 12 |
| 22 | -13.364 | 6.52 | air |  |
| 23 | infinity | 2.39 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.613029 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.4941 | 2.43944E-04 | 4.36627E-07 | -1.68648E-08 | -2.69631E-11 |
| 17 | 1.10014 | -2.76395E-04 | -4.48472E-06 | 7.67186E-08 | -1.81361E-10 |
| 20 | 1.10501 | -1.1413E-04 | 1.10058E-06 | -3.12154E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
