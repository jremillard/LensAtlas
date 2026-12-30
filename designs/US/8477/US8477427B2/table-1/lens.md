# Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.35 to 5.86

- lens: US8477427B2/table-1
- source: US8477427B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 29.3
- f_number: 3.35 to 5.86
- half_field_deg: 41.4 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped with
zoom lens system and method for zooming zoom lens system". It has 8 elements and 2 aspheric
surfaces. The focal length is 10.25 to 29.3 mm at f/3.35 to 5.86, with a half field of 41.4 to 16.2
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 10.25 | 3.35 | 41.4 | 21.19423 | 1.78577 | 9.57679 | 5.00019 |
| 2 | 17.3 | 4.27 | 26.4 | 8.53464 | 3.26871 | 15.50852 | 5.000506 |
| 3 | 29.3 | 5.86 | 16.2 | 0.99644 | 5.79284 | 25.60507 | 5.001398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.0024 | 1 | 1.864 / 40.6 | element 1 |
| 2 | 8.7029 | 4.9872 | air | asphere |
| 3 | 154.7731 | 1 | 1.651 / 56.2 | element 2 |
| 4 | 25.0298 | 2.1744 | air |  |
| 5 | 20.2406 | 2.4 | 1.84666 / 23.8 | element 3 |
| 6 | 68.0762 | d6 | air |  |
| 7 | 21.7375 | 1.5448 | 1.816 / 46.6 | element 4 |
| 8 | 86.5655 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 12.1294 | 2 | 1.755 / 52.3 | element 5 |
| 11 | -49.2501 | 4 | 2.0033 / 28.3 | element 6 |
| 12 | 49.9954 | 1.1718 | air |  |
| 13 | 59.1641 | 1 | 1.883 / 40.8 | element 7 |
| 14 | 6.7205 | 3.8 | 1.497 / 81.5 | element 8 |
| 15 | -23.6706 | d15 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | infinity | 3.07 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4692 | 3.1885E-06 | 1.658E-07 | -2.3601E-09 | 1.0594E-11 |
| 15 | -10.4484 | 2.7519E-06 | 2.9787E-06 | -1.6951E-07 | 5.2871E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 29.3 | mm | 0.117 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5 | mm | 0.051 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
