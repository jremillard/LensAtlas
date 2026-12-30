# Wide and fast zoom lens for an electronic camera, 7-21 mm, f/2, example 2

- lens: US6967782B2/example-2
- source: US6967782B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.9998 to 21
- f_number: 2.0065 to 2.5355
- half_field_deg: 38.15 to 14.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 15 elements and 3 aspheric
surfaces. The focal length is 6.9998 to 21 mm at f/2.0065 to 2.5355, with a half field of 38.15 to
14.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d19 | d21 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.9998 | 2.0065 | 38.15 | 38.23696 | 2.1 | 13.42309 | 3 | 2.4 | 0.0002157256 |
| 2 | 13.7009 | 2.1378 | 21.85 | 9.9572 | 7.45005 | 8.07305 | 2.83043 | 7.9196 | 0.0003046066 |
| 3 | 21 | 2.5355 | 14.7 | 2 | 13.52309 | 2 | 3.10552 | 13.71758 | 0.0005025113 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.8891 | 7.5 | 1.6968 / 55.53 | element 1 |
| 2 | 3494.1823 | 0.2 | air |  |
| 3 | 39.6809 | 1.5 | 1.7725 / 49.6 | element 2 |
| 4 | 15.6987 | 11 | air |  |
| 5 | -28.8752 | 1.5 | 1.56384 / 60.67 | element 3, asphere |
| 6 | 33.9701 | 5 | 1.84666 / 23.78 | element 4 |
| 7 | 55.2665 | d7 | air |  |
| 8 | -27.5606 | 0.9 | 1.7859 / 44.2 | element 5 |
| 9 | 20.316 | 4 | 1.6228 / 57.05 | element 6 |
| 10 | -30.0983 | 0.2 | air |  |
| 11 | 20.352 | 3.5 | 1.61772 / 49.81 | element 7, asphere |
| 12 | -30.0124 | d12 | air |  |
| 13 | infinity | 2.7647 | air | stop |
| 14 | -26.1295 | 2.5 | 1.801 / 34.97 | element 8 |
| 15 | -13.1776 | 1 | 1.51823 / 58.9 | element 9 |
| 16 | 23.2662 | d16 | air |  |
| 17 | 33.2133 | 1.2 | 1.84666 / 23.78 | element 10 |
| 18 | 12.8863 | 5 | 1.618 / 63.33 | element 11 |
| 19 | -53.3193 | d19 | air |  |
| 20 | 30.7837 | 4.5 | 1.6935 / 53.34 | element 12, asphere |
| 21 | -107.8863 | d21 | air |  |
| 22 | infinity | 17 | 1.51633 / 64.14 | element 13 |
| 23 | infinity | 1 | air |  |
| 24 | infinity | 1.6 | 1.54771 / 62.84 | element 14 |
| 25 | infinity | 1 | air |  |
| 26 | infinity | 0.75 | 1.52249 / 59.84 | element 15 |
| 27 | infinity | 1.3402 | air |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 2.0897E-05 | -3.4398E-08 | 0 |
| 11 | 0 | -3.6082E-05 | -1.0082E-07 | 7.8344E-10 |
| 20 | 0 | 3.7594E-06 | -3.851E-11 | 6.7843E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9998 | mm | 0.028 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 13.7009 | mm | 0.0548 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | Example 2 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.01 | printed | the table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last rows are the prism, filters and cover glass of the camera. The patent also prints spaces
  for an object at 200 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
