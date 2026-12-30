# Zoom lens, 8 elements, 28.8 to 78 mm, f/3.5 to 8.24

- lens: US5289317A/example-5
- source: US5289317A
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.8 to 78
- f_number: 3.5 to 8.24
- half_field_deg: 36.9 to 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements with 1
aspheric surface. The focal length is 28.8 to 78 mm at f/3.5 to 8.24, with a half field of 36.9 to
15.5 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 36.9 | 12.01 | 11.86 | 7.95799 |
| 2 | 78 | 8.24 | 15.5 | 1 | 2.5 | 48.15083 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -84.53 | 1.5 | 1.7725 / 49.6 |  |
| 2 | 18.21 | 2.17 | air |  |
| 3 | 21.31 | 4.58 | 1.68893 / 31.1 |  |
| 4 | 150.23 | d4 | air |  |
| 5 | 39.85 | 3.04 | 1.49831 / 65 |  |
| 6 | -51.65 | 0.15 | air |  |
| 7 | 14.63 | 3.25 | 1.5725 / 57.8 |  |
| 8 | 8638.77 | 0.57 | air |  |
| 9 | -41.74 | 5 | 1.80518 / 25.4 |  |
| 10 | 15.67 | 0.45 | air |  |
| 11 | 29.07 | 3.32 | 1.64769 / 33.8 |  |
| 12 | -21.54 | 1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -83.44 | 3.83 | 1.585 / 29.3 |  |
| 15 | -19.54 | 3.19 | air | asphere |
| 16 | -13.04 | 1.5 | 1.7725 / 49.6 |  |
| 17 | 1897.07 | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -1.06E-05 | -1.68E-07 | 1.57E-09 | -1.33E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | table |
| f_2 | focal length | position 2 | 78 | mm | 0.312 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text names surface 5 as the aspheric one. With these terms on surface 5 the light does not
  come together; on surface 15, which is aspheric in the sister examples 18 and 20, the lens is 16
  to 48 times sharper. They are given on surface 15.
- The space behind the stop also has a second value for an object at 1 m; the one for infinity is
  given.
- The table was read by an AI from the text of the patent and traced before it was taken.
