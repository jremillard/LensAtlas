# Wide-angle lens, 12 elements, 8.6 mm, f/4.05

- lens: US8223439B2/example-4
- source: US8223439B2
- example: Example 4, in text.md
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
| 2 | 18.8 | 15.34 | air |  |
| 3 | 34.655 | 1.8 | 1.804 / 46.6 | element 2 |
| 4 | 16.78 | 5.59 | air |  |
| 5 | -47.555 | 1.71 | 1.497 / 81.5 | element 3 |
| 6 | 13.587 | 7 | 1.8061 / 33.3 | element 4 |
| 7 | -49.423 | 2.42 | air |  |
| 8 | -20.234 | 3.72 | 1.883 / 40.8 | element 5 |
| 9 | 37.284 | 7.19 | air |  |
| 10 | 18.484 | 2 | 1.6727 / 32.1 | element 6 |
| 11 | -60.38 | 2.03 | air |  |
| 12 | infinity | 2.31 | air | stop |
| 13 | -26.891 | 1.3 | 1.883 / 40.8 | element 7 |
| 14 | 10.356 | 2.97 | 1.5927 / 35.3 | element 8 |
| 15 | -29.143 | 0.81 | air |  |
| 16 | 27.12 | 4.6 | 1.497 / 81.5 | element 9 |
| 17 | -11.055 | 1.49 | 1.8061 / 33.3 | element 10 |
| 18 | -248.175 | 0.22 | air |  |
| 19 | 84.255 | 4.97 | 1.497 / 81.5 | element 11 |
| 20 | -13.797 | 0.33 | air |  |
| 21 | 108.923 | 2.6 | 1.58313 / 59.4 | element 12, asphere |
| 22 | -57.478 | 40.017134 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -1.67951E-05 | 4.16847E-08 | -1.60921E-09 | 7.97209E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 40 | mm | 0.16 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
