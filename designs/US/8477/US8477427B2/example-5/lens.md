# Zoom lens, 8 elements, 10.25 to 29.3 mm, f/3.45 to 6.12

- lens: US8477427B2/example-5
- source: US8477427B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.25 to 29.3
- f_number: 3.45 to 6.12
- half_field_deg: 41.4 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical apparatus equipped with
zoom lens system and method for zooming zoom lens system". It has 8 elements and 2 aspheric
surfaces. The focal length is 10.25 to 29.3 mm at f/3.45 to 6.12, with a half field of 41.4 to 16.1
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

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 10.25 | 3.45 | 41.4 | 21.29573 | 14.64685 | 0.50004 |
| 2 | 17.3 | 4.43 | 26.3 | 8.5808 | 22.09392 | 0.500127 |
| 3 | 29.3 | 6.12 | 16.1 | 1.00965 | 34.76978 | 0.500363 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.1233 | 1 | 1.8061 / 40.4 | element 1 |
| 2 | 8.7561 | 5.5 | air | asphere |
| 3 | 82.6489 | 1 | 1.6968 / 55.5 | element 2 |
| 4 | 24.5803 | 2.7127 | air |  |
| 5 | 21.5657 | 2.2 | 1.84666 / 23.8 | element 3 |
| 6 | 67.1646 | d6 | air |  |
| 7 | 16.5245 | 1.55 | 1.816 / 46.6 | element 4 |
| 8 | -1644.54 | 1 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 13.4354 | 2 | 1.497 / 81.5 | element 5 |
| 11 | -32.6173 | 5 | 2.0033 / 28.3 | element 6 |
| 12 | -11300 | 1 | air |  |
| 13 | 405.87 | 1 | 1.883 / 40.8 | element 7 |
| 14 | 7.7525 | 3.8 | 1.497 / 81.5 | element 8 |
| 15 | -26.2988 | d15 | air | asphere |
| 16 | infinity | 3.07 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6143 | 1.0757E-05 | 6.9971E-07 | -8.7059E-09 | 5.4631E-11 |
| 15 | -3.7879 | 1.3194E-04 | 8.9518E-07 | 1.9802E-07 | -7.9333E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.25 | mm | 0.041 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 17.3 | mm | 0.0692 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 29.3 | mm | 0.117 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
