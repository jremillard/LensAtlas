# Zoom lens, 10 elements, 6.101 to 60.996 mm, f/2.88 to 4.77

- lens: US7679836B2/example-1
- source: US7679836B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.101 to 60.996
- f_number: 2.88 to 4.77
- half_field_deg: 30.336 to 3.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
equipped with the same". It has 10 elements and one aspheric surface. The focal length is 6.101 to
60.996 mm at f/2.88 to 4.77, with a half field of 30.336 to 3.35 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.1005 | 2.87759 | 30.33605 | 0.8 | 13.52229 | 8 | 3.61087 | 8.52896 | 0.496131 |
| 2 | 7.5637 | 3.23235 | 25.26675 | 1.61547 | 11.61222 | 6.11514 | 5.31518 | 9.01636 | 0.495817 |
| 3 | 60.9959 | 4.7653 | 3.3496 | 22.1186 | 1.99739 | 1.47215 | 14.98408 | 5.52445 | 0.494477 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.106 | 1.3 | 1.84666 / 23.9 | element 1 |
| 2 | 23.557 | 4.6 | 1.48749 / 70.2 | element 2 |
| 3 | -220.945 | 0.2 | air |  |
| 4 | 20.967 | 2.7 | 1.48749 / 70.2 | element 3 |
| 5 | 51.636 | d5 | air |  |
| 6 | 48.316 | 0.8 | 1.834807 / 42.7 | element 4 |
| 7 | 6.121 | 3.1 | air |  |
| 8 | -27.743 | 0.7 | 1.603112 / 60.6 | element 5 |
| 9 | 15.849 | 0.5 | air |  |
| 10 | 11.071 | 1.6 | 1.92286 / 18.9 | element 6 |
| 11 | 27.186 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 8.694 | 3 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -44.663 | 2.07 | air |  |
| 15 | 13.006 | 0.7 | 1.92286 / 18.9 | element 8 |
| 16 | 7.388 | 1.2 | air |  |
| 17 | 29.863 | 2 | 1.48749 / 70.2 | element 9 |
| 18 | -37.089 | 0.2 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 13.414 | 2 | 1.48749 / 70.2 | element 10 |
| 21 | 117.609 | d21 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9310444 | -3.423205E-05 | -6.262213E-07 | 1.482174E-08 | 5.602027E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1005 | mm | 0.0244 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.68844 | mm | 0.0388 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.5637 | mm | 0.0303 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.17585 | mm | 0.0407 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 60.9959 | mm | 0.244 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.68393 | mm | 0.0305 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints an "angle of view" of 60.6721 degrees and an "image height" of 7.14 mm. Both
  belong to the whole image, from corner to corner, so the half field is half the printed angle and
  the image height is about 3.57 mm.
