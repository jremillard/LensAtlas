# Zoom lens, 3 elements, 4 to 12 mm, f/2.8

- lens: US6362925B1/example-2
- source: US6362925B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 12
- f_number: 2.8
- half_field_deg: 28.1 to 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Lens group zoom lens system, and display
device having phototaking function". It has 3 elements and 2 aspheric surfaces. The focal length is
4 to 12 mm at f/2.8, with a half field of 28.1 to 9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 | d7 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 2.8 | 28.1 | 1 | 20.7976 | 1 | 6.032567 |
| 2 | 6.9 | 2.8 | 15.7 | 10.683 | 11.1147 | 0.8069 | 6.231833 |
| 3 | 12 | 2.8 | 9.2 | 19.3976 | 2.4 | 0.7706 | 6.278498 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.7492 | 3 | 1.51633 / 64.14 | element 1 |
| 2 | -359.6369 | d2 | air |  |
| 3 | 48.8774 | 0.8 | 1.51633 / 64.14 | element 2 |
| 4 | 6.8 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 6.7162 | 4.432 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -5.3034 | d7 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | -1.3357E-03 | -7.1453E-06 |
| 7 | 0 | 9.7405E-04 | -3.6001E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.0254 | mm | 0.0241 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 6.9 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 6.2185 | mm | 0.0249 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.2549 | mm | 0.025 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
