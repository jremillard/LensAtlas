# Zoom lens, 12 elements, 1 to 18.776 mm, f/2.87 to 4.46

- lens: US7692870B2/example-2
- source: US7692870B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 1 to 18.776
- f_number: 2.87 to 4.46
- half_field_deg: 37.58 to 2.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 2 aspheric surfaces. The focal length is 1 to 18.776 mm at f/2.87 to 4.46, with a half
field of 37.58 to 2.21 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.87 | 37.58 | 0.141 | 7.493 | 1.441 | 0.395 | 1.885 | 1.669 | 0.220372 |
| 2 | 2.595 | 3.76 | 15.735 | 2.203 | 3.863 | 0.028 | 1.996 | 1.032 | 2.522 | 0.219967 |
| 3 | 6.924 | 3.58 | 6.065 | 5.149 | 1.285 | 0.589 | 2.636 | 0.484 | 3.07 | 0.220348 |
| 4 | 18.776 | 4.46 | 2.205 | 6.842 | 0.597 | 0.269 | 2.956 | 1.979 | 1.574 | 0.220883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.511 | 0.358 | 1.90366 / 31.1 | element 1 |
| 2 | 6.508 | 1.218 | 1.497 / 81.6 | element 2 |
| 3 | -156.675 | 0.038 | air |  |
| 4 | 6.292 | 0.534 | 1.603 / 65.5 | element 3 |
| 5 | 30.571 | d5 | air |  |
| 6 | 13.388 | 0.132 | 1.755 / 52.3 | element 4 |
| 7 | 1.645 | 1.058 | air |  |
| 8 | -7.344 | 0.113 | 1.755 / 52.3 | element 5 |
| 9 | 4.406 | 0.066 | air |  |
| 10 | 3.098 | 0.437 | 1.92286 / 20.8 | element 6 |
| 11 | 9.643 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 2.718 | 0.753 | 1.618 / 63.4 | element 7, asphere |
| 14 | -6.815 | 0.019 | air |  |
| 15 | 2.333 | 0.482 | 1.603 / 65.5 | element 8 |
| 16 | 9.712 | 0.113 | 1.8061 / 33.3 | element 9 |
| 17 | 1.694 | d17 | air |  |
| 18 | -4.705 | 0.113 | 1.8061 / 40.7 | element 10 |
| 19 | -6.883 | d19 | air |  |
| 20 | 3.426 | 0.51 | 1.58913 / 61.3 | element 11, asphere |
| 21 | -3.371 | 0.104 | 1.92286 / 20.8 | element 12 |
| 22 | -4.857 | d22 | air |  |
| 23 | infinity | 0.269 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.2267 | -7.53075E-03 | 9.80418E-07 | -7.41406E-04 | 6.25055E-04 |
| 20 | -1.9803 | -3.55047E-04 | 2.03291E-03 | -1.73856E-03 | 5.39025E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.223 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 2.595 | mm | 0.0104 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.223 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 6.924 | mm | 0.0277 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.223 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 18.776 | mm | 0.0751 | printed | lens table of Example 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.223 | mm | 0.00939 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
