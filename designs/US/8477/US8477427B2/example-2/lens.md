# Zoom lens, 8 elements, 10 to 27 mm, f/3.5 to 5.6

- lens: US8477427B2/example-2
- source: US8477427B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 27
- f_number: 3.5 to 5.6
- half_field_deg: 42.2 to 17.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped with
zoom lens system and method for zooming zoom lens system". It has 8 elements and one aspheric
surface. The focal length is 10 to 27 mm at f/3.5 to 5.6, with a half field of 42.2 to 17.55
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 10 | 3.5 | 42.2 | 28.80009 | 19.72964 | 0.999946 |
| 2 | 15 | 4.1 | 30.05 | 14.29588 | 25.82014 | 0.99991 |
| 3 | 27 | 5.6 | 17.55 | 1.40325 | 40.43735 | 0.999777 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.3844 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 10.6 | 0.12 | 1.55389 / 38.1 | element 2 |
| 3 | 7.778 | 8.4137 | air | asphere |
| 4 | 21.8009 | 2 | 1.86074 / 23.1 | element 3 |
| 5 | 41.449 | d5 | air |  |
| 6 | 21.7685 | 2.2 | 1.497 / 81.6 | element 4 |
| 7 | -77.462 | 2.4786 | air |  |
| 8 | infinity | 1.2 | air | stop |
| 9 | 14.5431 | 4 | 1.5168 / 64.1 | element 5 |
| 10 | -16.1757 | 3.1 | 1.7725 / 49.6 | element 6 |
| 11 | 28 | 2 | air |  |
| 12 | 28 | 0.8 | 1.834 / 37.2 | element 7 |
| 13 | 8.9802 | 4 | 1.5168 / 64.1 | element 8 |
| 14 | -16.4808 | d14 | air |  |
| 15 | infinity | 3 | 1.5168 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | -0.9625 | 2.2189E-05 | 1.4059E-05 | -2.767E-07 | 1.8788E-09 | -2.5691E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
