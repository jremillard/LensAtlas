# Zoom lens, 9 elements, 10.25 to 29.3 mm, f/3.57 to 5.94

- lens: US7982965B2/example-2
- source: US7982965B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 29.3
- f_number: 3.57 to 5.94
- half_field_deg: 41.35 to 16.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped therewith
and method for manufacturing the zoom lens". It has 9 elements and 2 aspheric surfaces. The focal
length is 10.25 to 29.3 mm at f/3.57 to 5.94, with a half field of 41.35 to 16.15 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 10.25 | 3.57 | 41.35 | 27.5704 | 13.4226 | 5.400111 |
| 2 | 17.3 | 4.39 | 26.35 | 11.2409 | 20.9643 | 5.400143 |
| 3 | 29.3 | 5.94 | 16.15 | 1.5175 | 33.8011 | 5.400257 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.6241 | 2.3 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 8.7 | 5.5 | air | asphere |
| 3 | 350.5666 | 1 | 1.744 / 44.78 | element 2 |
| 4 | 26.2601 | 1.2515 | air |  |
| 5 | 19.1923 | 4.0078 | 1.84666 / 23.78 | element 3 |
| 6 | 81.1513 | d6 | air |  |
| 7 | 28.5021 | 2 | 1.83481 / 42.72 | element 4 |
| 8 | 10.2213 | 2.5 | 1.618 / 63.37 | element 5 |
| 9 | -39.1851 | 2.1349 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 11.3103 | 3.7408 | 1.741 / 52.64 | element 6 |
| 12 | 19.5341 | 1 | 1.66755 / 41.96 | element 7 |
| 13 | 11.656 | 2.1116 | air |  |
| 14 | 70.0187 | 2.0295 | 1.883 / 40.76 | element 8 |
| 15 | 9.0005 | 2.8 | 1.603 / 65.46 | element 9 |
| 16 | -18.3602 | d16 | air |  |
| 17 | infinity | 3.07 | 1.5168 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.4287 | -3.5184E-06 | -2.7293E-08 | 0 | 0 |
| 2 | -1.1452 | 1.4798E-04 | 3.7193E-07 | 1.9371E-09 | 2.4306E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 29.3 | mm | 0.117 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
