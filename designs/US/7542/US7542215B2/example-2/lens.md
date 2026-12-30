# Zoom lens, 5 elements, 6.2 to 17.5 mm, f/3 to 5.16

- lens: US7542215B2/example-2
- source: US7542215B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 17.5
- f_number: 3 to 5.16
- half_field_deg: 33.1 to 12.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 3 aspheric surfaces. The focal length is 6.2 to 17.5 mm at f/3 to 5.16,
with a half field of 33.1 to 12.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.225 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 6.2 | 3 | 33.1 | 12.32519 | 9.05248 | 0.645032 |
| 2 | 9.5 | 3.63 | 21.9 | 5.88179 | 11.56102 | 0.64517 |
| 3 | 17.5 | 5.16 | 12.15 | 0.34771 | 17.64232 | 0.645662 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.0066 | 1 | 1.85135 / 40.1 | element 1 |
| 2 | 4.6337 | 1.5818 | air | asphere |
| 3 | 7.2587 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 15.2731 | d4 | air |  |
| 5 | 4.8102 | 1.9 | 1.6935 / 53.22 | element 3 |
| 6 | -50.9451 | 0.5 | air | asphere |
| 7 | 829.9079 | 0.8 | 1.84666 / 23.78 | element 4 |
| 8 | 5.3589 | 0.45 | air |  |
| 9 | -31.7966 | 1 | 1.73077 / 40.51 | element 5 |
| 10 | -6.327 | d10 | air | asphere |
| 11 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.4 | air |  |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.8924 | 5.9039E-04 | 2.6928E-06 | 2.5233E-07 | -2.8542E-09 |
| 6 | 68.7065 | 2.2355E-03 | -3.1159E-05 | 1E-14 | 1E-16 |
| 10 | 1.709 | 4.0791E-04 | 4.5789E-05 | 7.9221E-06 | 1E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.44474 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.44474 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.44474 | mm | 0.00875 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 0.645032),
  `bf_2` (calculated 0.64517), `bf_3` (calculated 0.645662). The patent means something else, or the
  number was misread.
