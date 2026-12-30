# Zoom lens, 5 elements, 5.9 to 9.5 mm, f/2.97 to 3.6

- lens: US7542215B2/example-3
- source: US7542215B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.9 to 9.5
- f_number: 2.97 to 3.6
- half_field_deg: 34.35 to 21.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 3 aspheric surfaces. The focal length is 5.9 to 9.5 mm at f/2.97 to
3.6, with a half field of 34.35 to 21.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.25995 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.9 | 2.97 | 34.35 | 13.88667 | 6.71122 | 2.219856 |
| 2 | 9.5 | 3.6 | 21.9 | 5.98922 | 9.27241 | 2.21998 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.3978 | 1 | 1.85135 / 40.1 | element 1 |
| 2 | 5.0211 | 1.5741 | air | asphere |
| 3 | 7.7993 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 17.1249 | d4 | air |  |
| 5 | 4.8678 | 1.8 | 1.6935 / 53.22 | element 3 |
| 6 | 295.5644 | 0.1129 | air | asphere |
| 7 | 35.0414 | 1.7251 | 1.84666 / 23.78 | element 4 |
| 8 | 5.3343 | 0.5199 | air |  |
| 9 | -157.7674 | 1 | 1.6935 / 53.22 | element 5 |
| 10 | -7.547 | d10 | air | asphere |
| 11 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.4 | air |  |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.7285 | 3.019E-04 | -1.8369E-07 | 1.7019E-07 | -2.1149E-09 |
| 6 | -100 | 1.529E-03 | 3.7843E-06 | -3.1287E-06 | -8.7885E-08 |
| 10 | -1.8775 | -5.2515E-04 | -8.7225E-06 | 1.1598E-05 | 8.707E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.0196 | mm | 0.00808 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.0196 | mm | 0.00808 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 2.21986),
  `bf_2` (calculated 2.21998). The patent means something else, or the number was misread.
