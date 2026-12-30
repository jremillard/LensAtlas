# Projection zoom lens, 20 elements, -6.89 mm, f/3

- lens: US9041848B2/example-4
- source: US9041848B2
- example: Example 4, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -6.89
- f_number: 3
- half_field_deg: 62.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Imaging optical system, and projection-type image
display apparatus and image pickup apparatus using the same". It has 20 elements with 4 aspheric
surfaces. The focal length is -6.89 mm at f/3, with a half field of 62.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 31. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d30 | d32 | d42 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | -6.89 | 3 | 62.1 | 3.66 | 7.82 | 3.218564 | 667 |
| 2 | not given | 3 | not given | 9.39 | 2.1 | 3.225924 | 400 |
| 3 | not given | 3 | not given | 0.85 | 10.64 | 3.21485 | 1000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.035 | 3.33 | 1.768 / 49.2 | asphere |
| 2 | 13.997 | 4.9 | air | asphere |
| 3 | 18.992 | 3.23 | 1.799 / 29.8 |  |
| 4 | 8.723 | 5.55 | air |  |
| 5 | -237.318 | 1.01 | 1.784 / 26.2 |  |
| 6 | 14.347 | 1.41 | air |  |
| 7 | 41.907 | 1.7 | 1.772 / 49.5 |  |
| 8 | -726.137 | 0.5 | air |  |
| 9 | 28.677 | 12.6 | 1.772 / 49.5 |  |
| 10 | -15.734 | 1.56 | air |  |
| 11 | 79.794 | 1.61 | 1.696 / 55.5 |  |
| 12 | -10.728 | 1 | 1.805 / 25.4 |  |
| 13 | 10.306 | 1.94 | 1.563 / 60.6 |  |
| 14 | -34.894 | 11 | air |  |
| 15 | -184.875 | 2.53 | 1.799 / 29.8 |  |
| 16 | -28.022 | 0.2 | air |  |
| 17 | 20.765 | 4.02 | 1.805 / 25.4 |  |
| 18 | 390.472 | 7.06 | air |  |
| 19 | infinity | 9.19 | air |  |
| 20 | -12.985 | 1.5 | 1.805 / 25.4 |  |
| 21 | -99.493 | 5.1 | air |  |
| 22 | -17.029 | 5.07 | 1.805 / 25.4 |  |
| 23 | -15.357 | 0.5 | air |  |
| 24 | 457.856 | 6.09 | 1.772 / 49.5 |  |
| 25 | -35.37 | 1.52 | air |  |
| 26 | 944.629 | 2.95 | 1.805 / 25.4 |  |
| 27 | -75.396 | 0.5 | air |  |
| 28 | 62.959 | 3.27 | 1.805 / 25.4 |  |
| 29 | 1070.925 | 23.01 | air |  |
| 30 | infinity | d30 | air |  |
| 31 | -87.951 | 1 | 1.487 / 70.2 |  |
| 32 | -162.164 | d32 | air |  |
| 33 | -12.686 | 2.36 | 1.799 / 29.8 |  |
| 34 | 39.274 | 5.46 | 1.772 / 49.5 |  |
| 35 | -31.754 | 0.5 | air |  |
| 36 | 67.885 | 7.51 | 1.496 / 81.5 |  |
| 37 | -32.069 | 0.5 | air |  |
| 38 | -625 | 7.32 | 1.677 / 54.8 | asphere |
| 39 | -22.773 | 2 | air | asphere |
| 40 | infinity | 30 | 1.516 / 64.1 | plane plate |
| 41 | infinity | 19 | 1.805 / 25.4 | plane plate |
| 42 | infinity | d42 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.893E-05 | -2.472E-07 | 5.381E-10 | -3.802E-13 | -4.379E-16 | 7.3562E-19 |
| 2 | 0 | 1.807E-06 | 3.83E-07 | -5.955E-09 | 3.466E-12 | 1.604E-13 | -5.7934E-16 |
| 38 | 0 | -1.89E-05 | -1.774E-08 | 2.406E-11 | -2.501E-14 | 7.008E-17 | 0 |
| 39 | 0 | 7.924E-06 | -2.017E-08 | 7.022E-11 | -1.408E-13 | 3.292E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -6.89 | mm | 0.0689 | printed | Numerical Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image circle has a diameter of 26.2. The lens makes an image of the display between its two
  parts, so the focal length is negative.
- The display distance is not printed; the paraxial image distance behind the last prism is used.
- The positions are three screen distances: 667, 400 and 1000. The printed focal length belongs to
  the lens as a whole; only the first position is compared.
- Stop: the text does not give its place. It is put where a ray that leaves the display parallel to
  the axis crosses the axis; projectors with a prism in front of the display are usually built so.
- The table was read by an AI from the text of the patent and traced before it was taken.
