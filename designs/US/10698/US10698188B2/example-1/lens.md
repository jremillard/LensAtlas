# Zoom lens, 12 elements, 28.5 to 78.9 mm, f/3.6 to 5.6

- lens: US10698188B2/example-1
- source: US10698188B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.5 to 78.9
- f_number: 3.6 to 5.6
- half_field_deg: 38.2 to 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, imaging
apparatus, and method for manufacturing variable magnification optical system". It has 12 elements
and 2 aspheric surfaces. The focal length is 28.5 to 78.9 mm at f/3.6 to 5.6, with a half field of
38.2 to 14.6 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.5 | 3.6 | 38.2 | 1.5 | 22.13 | 4 | 5 | 20.94 |
| 2 | 49.2 | 5 | 22.8 | 17.68 | 10 | 5.3 | 3.7 | 31.53 |
| 3 | 78.9 | 5.6 | 14.6 | 33.08 | 2.5 | 6 | 3 | 42.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.8451 | 1.7 | 1.84666 / 63.34 | element 1 |
| 2 | 49.2913 | 6.13 | 1.6968 / 55.52 | element 2 |
| 3 | 330 | d3 | air |  |
| 4 | 79.1 | 1.35 | 1.755 / 52.34 | element 3, asphere |
| 5 | 16.5989 | 7.79 | air |  |
| 6 | -50.9281 | 1.3 | 1.72916 / 54.61 | element 4 |
| 7 | 109.884 | 0.1 | air |  |
| 8 | 30.8619 | 3.36 | 1.84666 / 23.8 | element 5 |
| 9 | 104.8439 | d9 | air |  |
| 10 | 123.7807 | 2.52 | 1.5186 / 69.89 | element 6 |
| 11 | -38.2947 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 16.5221 | 4 | 1.59319 / 67.9 | element 7 |
| 14 | -32.3462 | 1.44 | 1.84666 / 23.8 | element 8 |
| 15 | 221.1481 | 4 | air |  |
| 16 | -154.6423 | 2.69 | 1.64769 / 33.73 | element 9 |
| 17 | -14.3173 | 1.26 | 1.60738 / 56.74 | element 10 |
| 18 | 30.5152 | d18 | air |  |
| 19 | 32.4553 | 5.03 | 1.48749 / 70.31 | element 11 |
| 20 | -26.6257 | 3.96 | air |  |
| 21 | -12.7834 | 1.5 | 1.7725 / 49.62 | element 12 |
| 22 | -26.6557 | d22 | air | asphere |
| 23 | infinity | 2 | 1.5168 / 63.88 |  |
| 24 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.2707E-06 | -8.695E-09 | 2.5144E-11 | -2.724E-14 |
| 22 | 0 | 1.4584E-05 | 1.5501E-08 | 3.0916E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.2 deg, position 1 | 21.6 | mm | 0.432 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 49.2 | mm | 0.197 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 78.9 | mm | 0.316 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
