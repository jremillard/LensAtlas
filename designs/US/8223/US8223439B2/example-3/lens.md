# Wide-angle lens, 12 elements, 8.6 mm, f/4.05

- lens: US8223439B2/example-3
- source: US8223439B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.6
- f_number: 4.05
- half_field_deg: 89.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and image pickup
apparatus having the optical system". It has 12 elements and one aspheric surface. The focal length
is 8.6 mm at f/4.05, with a half field of 89.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62 | 2.6 | 1.883 / 40.8 | element 1 |
| 2 | 18.8 | 14.93 | air |  |
| 3 | 35.322 | 1.8 | 1.804 / 46.6 | element 2 |
| 4 | 16.287 | 5.48 | air |  |
| 5 | -46.223 | 1.76 | 1.497 / 81.5 | element 3 |
| 6 | 13.376 | 7 | 1.8061 / 33.3 | element 4 |
| 7 | -47.309 | 2.2 | air |  |
| 8 | -20.1 | 3.89 | 1.883 / 40.8 | element 5 |
| 9 | 40.029 | 7.5 | air |  |
| 10 | 18.752 | 2 | 1.6727 / 32.1 | element 6 |
| 11 | -59.051 | 2.14 | air |  |
| 12 | infinity | 2.09 | air | stop |
| 13 | -26.832 | 1.3 | 1.883 / 40.8 | element 7 |
| 14 | 11.24 | 2.99 | 1.5927 / 35.3 | element 8 |
| 15 | -29.783 | 0.81 | air |  |
| 16 | 27.363 | 4.6 | 1.497 / 81.5 | element 9 |
| 17 | -11.048 | 1.5 | 1.8061 / 33.3 | element 10 |
| 18 | -167.229 | 0.26 | air |  |
| 19 | 83.923 | 5.22 | 1.456 / 90.3 | element 11 |
| 20 | -14.175 | 0.34 | air |  |
| 21 | 117.39 | 2.6 | 1.58313 / 59.4 | element 12, asphere |
| 22 | -48.28 | 39.988692 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -1.76963E-05 | 3.26383E-08 | -1.05539E-09 | 4.81924E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40 | mm | 0.16 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
