# Zoom lens, 11 elements, 5.9 to 35.404 mm, f/3.6 to 3.88

- lens: US6924938B2/example-1-lens-table-5
- source: US6924938B2
- example: Example 1 lens table 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 35.404
- f_number: 3.6 to 3.88
- half_field_deg: 38.2 to 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and mobile information
terminal". It has 11 elements and 3 aspheric surfaces. The focal length is 5.9 to 35.404 mm at f/3.6
to 3.88, with a half field of 38.2 to 7.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9 | 3.6 | 38.2 | 1 | 16.155 | 1.928 | 1.000166 |
| 2 | 13.702 | not given | not given | 8.393 | 6.412 | 6.451 | 1.00049 |
| 3 | 35.404 | 3.88 | 7.5 | 18.941 | 1.011 | 8.975 | 0.99975 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.793 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 22.685 | 4.517 | 1.497 / 81.6 | element 2 |
| 3 | 124.293 | 0.1 | air |  |
| 4 | 22.311 | 2.647 | 1.883 / 40.8 | element 3 |
| 5 | 49.396 | d5 | air |  |
| 6 | 35.371 | 0.8 | 1.7552 / 27.5 | element 4, asphere |
| 7 | 5.412 | 4.129 | air |  |
| 8 | -13.289 | 0.8 | 1.58913 / 61.3 | element 5 |
| 9 | 7.995 | 2.469 | 1.84666 / 23.8 | element 6 |
| 10 | 421.332 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 7.562 | 1.898 | 1.734 / 51.1 | element 7, asphere |
| 13 | -38.284 | 2.067 | air |  |
| 14 | -35.087 | 0.8 | 1.834 / 37.3 | element 8 |
| 15 | 7.872 | 2.492 | 1.744 / 44.9 | element 9 |
| 16 | -4.88 | 1.587 | 1.80518 / 25.5 | element 10 |
| 17 | 551.001 | 5.986 | air | asphere |
| 18 | 9.387 | 1.699 | 1.51742 / 52.2 | element 11 |
| 19 | 21.436 | d19 | air |  |
| 20 | infinity | 1.98 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -15.51346 | 1.19918E-04 | -1.08642E-06 | 1.01994E-08 | -4.97906E-11 |
| 12 | 0.54508 | -2.9381E-04 | -5.7652E-06 | 8.86556E-08 | -1.12299E-08 |
| 17 | -2185.272 | 6.31874E-04 | 1.34142E-05 | 4.20069E-07 | 3.70498E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 1 lens table 5 in text.md |
| f_2 | focal length | position 2 | 13.702 | mm | 0.0548 | printed | lens table of Example 1 lens table 5 in text.md |
| f_3 | focal length | position 3 | 35.404 | mm | 0.142 | printed | lens table of Example 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
