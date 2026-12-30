# Zoom lens, 7 elements, 4.52515 to 12.89196 mm, f/2.6711 to 4.4763

- lens: US6809879B2/example-5
- source: US6809879B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52515 to 12.89196
- f_number: 2.6711 to 4.4763
- half_field_deg: 33.2 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.52515 to 12.89196 mm at
f/2.6711 to 4.4763, with a half field of 33.2 to 12.4 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.52515 | 2.6711 | 33.2 | 12.92228 | 2.53628 | 0.92173 |
| 2 | 8.68502 | 3.6016 | 18.2 | 4.23438 | 7.22848 | 1.27616 |
| 3 | 12.89196 | 4.4763 | 12.4 | 1.5 | 12.85864 | 0.95077 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.1337 | 0.7 | 1.7432 / 49.34 | element 1 |
| 2 | 5.0405 | 2 | air | asphere |
| 3 | 7.8601 | 1.8 | 1.84666 / 23.78 | element 2 |
| 4 | 12.3412 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 3.6368 | 2 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 10 | 0.7 | 1.76182 / 26.52 | element 4 |
| 8 | 2.9808 | 0.4 | air |  |
| 9 | 9.0622 | 0.7 | 1.59551 / 39.24 | element 5 |
| 10 | 5 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | -141.3919 | d11 | air |  |
| 12 | 17.3027 | 1.8 | 1.48749 / 70.23 | element 7 |
| 13 | -16.4797 | d13 | air |  |
| 14 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 18 | infinity | 1.2111 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.6041E-04 | 3.9242E-06 | -1.7226E-06 |
| 6 | 0 | -0.0010437 | -6.3082E-06 | -9.2395E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52515 | mm | 0.0181 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.68502 | mm | 0.0347 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 12.89196 | mm | 0.0516 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2111 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2111 | mm | 0.05 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2111 | mm | 0.05 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A6 of surface 6: the patent prints 6.3082e-06. With that number rays don't focus. With the
  opposite sign they do, at all positions, so the printed number is a misprint and -6.3082e-06 is
  used.
